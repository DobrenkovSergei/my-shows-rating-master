import json

import pytest
from fastapi import status
from fastapi.exceptions import HTTPException
from httpx import AsyncClient
from pydantic import BaseModel
from pydantic_core import Url
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import SeriesStatus
from app.fastapi.app import app
from app.postgresql.client import postgresql_client
from app.series.models import SeriesModel
from app.series.schemas import (
    CreateSeriesPayload,
    SeriesResponse,
    UpdateSeriesPayload,
)
from app.series.service import SeriesService

LENGHT = 3


@pytest.fixture
async def session():
    await postgresql_client.init(null_poll_class=True)
    async for session in postgresql_client.get_session():
        yield session


async def test_create_series(async_client: AsyncClient, session: AsyncSession):
    series_service = SeriesService(session=session)

    payload = {
        'name': 'Любовь и тайны санрайз бич',
        'photo': 'http://example.com/new_photo.jpg',
        'rating': 7,
        'status': SeriesStatus.will_watch.value,
        'review': 'Классика',
    }

    created_series = None

    try:
        response = await async_client.post('/series', json=payload)

        assert response.status_code == status.HTTP_201_CREATED

        payload_data = CreateSeriesPayload.model_validate(payload)
        created_series = SeriesResponse.model_validate(response.json())

        assert created_series.name == payload_data.name
        assert created_series.photo == payload_data.photo
        assert created_series.rating == payload_data.rating
        assert created_series.status == payload_data.status
        assert created_series.review == payload_data.review

    finally:
        if created_series:
            await series_service.delete(created_series.id)


@pytest.fixture
async def series(session: AsyncSession):
    series_service = SeriesService(session=session)
    pld = CreateSeriesPayload(
        name='Очень стремные дела первый сезон',
        photo=Url('http://example.com/photos'),
        rating=8,
        status=SeriesStatus.watched,
        review='Отличный сериал, рекомендую к просмотру!',
    )
    series = await series_service.create(pld)

    yield series

    try:
        await series_service.delete(series.id)
    except HTTPException as e:
        if e.status_code != 404:
            raise


@pytest.fixture
async def series_with_specific_rating(session: AsyncSession):
    series_service = SeriesService(session=session)
    created_series_ids: list[int] = []

    for rating in range(5, 8):
        for i in range(LENGHT):
            created_series = await series_service.create(
                CreateSeriesPayload(
                    name=f'Сериал с рейтингом {rating} - {i}',
                    photo=Url(f'http://example.com/photo{rating}.jpg'),
                    rating=rating,
                    status=SeriesStatus.watched,
                    review=f'Обзор сериала с рейтингом {rating}',
                )
            )
            created_series_ids.append(created_series.id)

    yield created_series_ids

    for series_id in created_series_ids:
        await series_service.delete(series_id)


@pytest.fixture
async def series_with_specific_status(session: AsyncSession):
    series_service = SeriesService(session=session)
    created_series_ids: list[int] = []

    series_statuses = [SeriesStatus.watched, SeriesStatus.watching, SeriesStatus.will_watch]

    for series_status in series_statuses:
        for i in range(LENGHT):
            created_series = await series_service.create(
                CreateSeriesPayload(
                    name=f'Сериал со статусом {series_status} - {i}',
                    photo=Url(f'http://example.com/{series_status}.jpg'),
                    rating=7,
                    status=series_status,
                    review=f'Обзор сериала со статусом {series_status}',
                )
            )
            created_series_ids.append(created_series.id)

    yield created_series_ids

    for series_id in created_series_ids:
        await series_service.delete(series_id)


def safe_json(payload: BaseModel):
    return json.loads(payload.model_dump_json())


@pytest.fixture
async def async_client():
    async with AsyncClient(app=app, base_url='http://127.0.0.1:8000/api/v1') as ac:
        yield ac


@pytest.fixture
async def update_series_payload():
    return UpdateSeriesPayload(
        name='Очень стремные дела последний сезон',
        photo=Url('http://example.com/new_photos'),
        rating=9,
        status=SeriesStatus.watched,
        review='После просмотра всего сериала мнение только улучшилось.',
    )


async def test_get_series(series: SeriesModel, async_client: AsyncClient):
    response = await async_client.get(f'/series/{series.id}')

    assert response.status_code == status.HTTP_200_OK

    data = SeriesResponse.model_validate(response.json())

    assert data.id == series.id
    assert data.name == series.name
    assert str(data.photo) == series.photo
    assert data.rating == series.rating
    assert data.status == series.status
    assert data.review == series.review


async def test_list_series(series: SeriesModel, async_client: AsyncClient):
    response = await async_client.get('/series')

    assert response.status_code == status.HTTP_200_OK

    series_list = [SeriesResponse.model_validate(item) for item in response.json()]

    found_series_list = [item for item in series_list if item.id == series.id]

    assert any(found_series_list)

    found_series = found_series_list[0]

    assert found_series.id == series.id
    assert found_series.name == series.name
    assert str(found_series.photo) == series.photo
    assert found_series.rating == series.rating
    assert found_series.status == series.status
    assert found_series.review == series.review


async def test_update_series(
    series: SeriesModel, update_series_payload: UpdateSeriesPayload, async_client: AsyncClient
):
    response = await async_client.put(
        f'/series/{series.id}', json=safe_json(update_series_payload)
    )

    assert response.status_code == status.HTTP_200_OK

    data = SeriesResponse.model_validate(response.json())

    assert data.id == series.id
    assert data.name == update_series_payload.name
    assert data.photo == update_series_payload.photo
    assert data.rating == update_series_payload.rating
    assert data.status == update_series_payload.status
    assert data.review == update_series_payload.review


async def test_delete_series(series: SeriesModel, async_client: AsyncClient):
    response = await async_client.delete(f'/series/{series.id}')

    assert response.status_code == status.HTTP_204_NO_CONTENT


async def test_list_series_with_rating_filter(
    async_client: AsyncClient,
    series_with_specific_rating: list[int],
):
    response = await async_client.get('/series', params={'rating': 6})

    assert response.status_code == status.HTTP_200_OK
    series_list = [SeriesResponse.model_validate(item) for item in response.json()]

    assert len(series_list) == LENGHT

    for series in series_list:
        assert series.rating == 6


async def test_list_series_with_status_filter(
    async_client: AsyncClient,
    series_with_specific_status: list[int],
):
    response = await async_client.get('/series', params={'status': SeriesStatus.watching.value})

    assert response.status_code == status.HTTP_200_OK
    series_list = [SeriesResponse.model_validate(item) for item in response.json()]

    assert len(series_list) == LENGHT

    for series in series_list:
        assert series.status == SeriesStatus.watching
