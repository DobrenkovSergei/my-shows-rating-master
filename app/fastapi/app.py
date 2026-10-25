from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.infrastructure.loggers import app_logger, bind_loggers
from app.postgresql.client import postgresql_client
from app.settings import settings

from .error_handlers import bind_error_handlers
from .middlewares import bind_middleware
from .routers import v1_router

bind_loggers()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app_logger.info(f'Running app with {settings.ENV} config')

    await postgresql_client.init()

    yield

    await postgresql_client.deinit()


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f'{settings.API_PATH_PREFIX}/openapi.json',
    docs_url=f'{settings.API_PATH_PREFIX}/docs',
    lifespan=lifespan,
)

app.include_router(v1_router, prefix=settings.API_PATH_PREFIX)

bind_middleware(app)
bind_error_handlers(app)

if settings.USE_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_methods=['*'],
        allow_headers=['*'],
        expose_headers=['x-total-count', 'x-total-pages'],
    )
