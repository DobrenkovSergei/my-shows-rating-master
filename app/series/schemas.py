from pydantic import AnyHttpUrl, Field

from app.core.base_schema import BaseSchema
from app.core.enums import SeriesRatingRange, SeriesSortDirection, SeriesStatus


class CreateSeriesPayload(BaseSchema):
    name: str = Field(min_length=1, max_length=255)
    photo: AnyHttpUrl | None = None
    rating: int | None = Field(None, ge=1, le=10)
    status: SeriesStatus
    review: str | None = Field(None, max_length=4095)


class UpdateSeriesPayload(CreateSeriesPayload):
    pass


class SeriesResponse(BaseSchema):
    id: int
    name: str
    photo: AnyHttpUrl | None = None
    rating: int | None = None
    status: SeriesStatus
    review: str | None = None


class SeriesFilter(BaseSchema):
    rating: int | None = None
    status: SeriesStatus | None = None
    sort: SeriesSortDirection = SeriesSortDirection.ID_ASC
    rating_range: SeriesRatingRange | None = None
    page: int = 0
