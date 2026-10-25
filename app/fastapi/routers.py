from fastapi import APIRouter

from app.series.router import series

v1_router = APIRouter(prefix='/v1')

v1_router.include_router(series)
