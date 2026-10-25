import math

from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.series.schemas import (
    CreateSeriesPayload,
    SeriesFilter,
    SeriesResponse,
    UpdateSeriesPayload,
)
from app.series.service import SeriesService

series = APIRouter(prefix='/series', tags=['🎥 Series'])


@series.get('/hack_server')
async def hack_server():
    raise HTTPException(status_code=500, detail="Simulated server error")


@series.get('', response_model=list[SeriesResponse])
async def list_series(
    response: Response, filter: SeriesFilter = Depends(), service: SeriesService = Depends()
):
    count = await service.count(filter)
    response.headers['x-total-count'] = str(count)
    response.headers['x-total-pages'] = str(math.ceil(count / 5))
    return await service.list(filter)


@series.post('', response_model=SeriesResponse, status_code=status.HTTP_201_CREATED)
async def create_series(create_data: CreateSeriesPayload, service: SeriesService = Depends()):
    return await service.create(create_data)


@series.get('/{id}', response_model=SeriesResponse)
async def get_series(
    id: int,
    service: SeriesService = Depends(),
):
    series_instance = await service.get(id)
    return series_instance


@series.put('/{id}', response_model=SeriesResponse)
async def update_series(
    id: int,
    update_data: UpdateSeriesPayload,
    service: SeriesService = Depends(),
):
    updated_series = await service.update(id, update_data)
    return updated_series


@series.delete('/{id}', status_code=204)
async def delete_series(id: int, service: SeriesService = Depends()):
    await service.delete(id)
