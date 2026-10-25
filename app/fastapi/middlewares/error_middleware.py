import traceback

from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from starlette.middleware.base import (
    BaseHTTPMiddleware,
    RequestResponseEndpoint,
)

from app.fastapi.errors import ApiError
from app.infrastructure.loggers import app_logger


class ErrorMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        try:
            return await call_next(request)
        except IntegrityError as e:
            app_logger.error(f'Integrity error: {e}')
            detail = {'detail': 'Сериал с таким названием уже существует'}
            response = JSONResponse(status_code=400, content=detail)
            return response
        except Exception as e:
            app_logger.error(traceback.format_exc())
            app_logger.error(f'Internal server error: {e}')

            raise ApiError()
