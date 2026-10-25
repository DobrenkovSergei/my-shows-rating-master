from fastapi import Depends, HTTPException
from sqlalchemy import UnaryExpression, asc, desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import SeriesRatingRange, SeriesSortDirection
from app.postgresql.client import postgresql_client
from app.series.models import SeriesModel
from app.series.schemas import (
    CreateSeriesPayload,
    SeriesFilter,
    UpdateSeriesPayload,
)


class SeriesService:
    def __init__(self, session: AsyncSession = Depends(postgresql_client.get_session)) -> None:
        self.session = session

    async def create(self, create_payload: CreateSeriesPayload) -> SeriesModel:
        instance = SeriesModel(
            name=create_payload.name,
            photo=str(create_payload.photo) if create_payload.photo else None,
            rating=create_payload.rating,
            status=create_payload.status,
            review=create_payload.review,
        )
        self.session.add(instance)
        await self.session.commit()
        await self.session.refresh(instance)
        return instance

    async def get(self, id: int) -> SeriesModel:
        result = await self.session.execute(select(SeriesModel).filter(SeriesModel.id == id))
        instance = result.scalars().first()
        if instance is None:
            raise HTTPException(status_code=404, detail=f'Series with id {id} not found')
        return instance

    SORT_MAP: dict[SeriesSortDirection, UnaryExpression[int | None]] = {
        SeriesSortDirection.ID_ASC: asc(SeriesModel.id),
        SeriesSortDirection.ED_DESC: desc(SeriesModel.id),
        SeriesSortDirection.RATING_ASC: asc(SeriesModel.rating),
        SeriesSortDirection.RATING_DESC: desc(SeriesModel.rating),
    }

    def build_query(self, filter: SeriesFilter, disable_pagination: bool = False):
        query = select(SeriesModel)

        if filter.rating:
            query = query.filter(SeriesModel.rating == filter.rating)
        if filter.status:
            query = query.filter(SeriesModel.status == filter.status)
        if filter.sort:
            query = query.order_by(self.SORT_MAP[filter.sort])
            if filter.sort in (SeriesSortDirection.RATING_ASC, SeriesSortDirection.RATING_DESC):
                query = query.filter(SeriesModel.rating.isnot(None))
        if filter.rating_range:
            if filter.rating_range == SeriesRatingRange.LT_4:
                query = query.filter(SeriesModel.rating < 4)
            elif filter.rating_range == SeriesRatingRange.GT4_LT8:
                query = query.filter(SeriesModel.rating >= 4, SeriesModel.rating < 8)
            elif filter.rating_range == SeriesRatingRange.GT_8:
                query = query.filter(SeriesModel.rating >= 8)
            elif filter.rating_range == SeriesRatingRange.NULL:
                query = query.filter(SeriesModel.rating.is_(None))

        if not disable_pagination:
            query = query.limit(5).offset(filter.page * 5)

        return query

    async def list(self, filter: SeriesFilter) -> list[SeriesModel]:
        result = await self.session.execute(self.build_query(filter))
        return list(result.scalars().all())

    async def count(self, filter: SeriesFilter) -> int:
        query = select(func.count()).select_from(
            self.build_query(filter, disable_pagination=True).subquery()
        )
        result = await self.session.execute(query)
        return result.scalar_one()

    async def update(self, id: int, update_payload: UpdateSeriesPayload) -> SeriesModel:
        instance = await self.get(id)
        instance.name = update_payload.name
        instance.photo = str(update_payload.photo) if update_payload.photo else None
        instance.rating = update_payload.rating
        instance.status = update_payload.status
        instance.review = update_payload.review
        await self.session.commit()
        await self.session.refresh(instance)
        return instance

    async def delete(self, id: int) -> None:
        instance = await self.get(id)
        await self.session.delete(instance)
        await self.session.commit()


series_service = SeriesService()
