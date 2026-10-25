from typing import Any, Dict

from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.fastapi.errors import ApiError, NotImplementedEndpointError


def get_custom_validation_openapi_response() -> Dict[str, Any]:
    return {
        "description": "Validation Error",
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "properties": {
                        "error": {"type": "string", "enum": ["validation error"]},
                        "detail": {"$ref": "#/components/schemas/HTTPValidationError"},
                    },
                }
            }
        },
    }


def bind_error_handler(app: FastAPI):
    async def error_handler(request: Request, exc: ApiError):
        data: dict[str, Any] = {'error': exc.error}
        if exc.detail:
            data.update(detail=exc.detail)

        return JSONResponse(status_code=exc.status_code, content=jsonable_encoder(data))

    app.exception_handlers[ApiError] = error_handler


def bind_validattion_error_handler(app: FastAPI):
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=jsonable_encoder({'error': 'validation error', 'detail': exc.errors()}),
        )

    app.exception_handlers[RequestValidationError] = validation_exception_handler

    openapi_schema = app.openapi()
    paths = openapi_schema.get('paths') or {}
    for _, method_item in paths.items():
        for _, param in method_item.items():
            responses = param.get('responses')

            if '422' in responses:
                del responses['422']

            responses[status.HTTP_400_BAD_REQUEST] = get_custom_validation_openapi_response()

    app.openapi_schema = openapi_schema


def bind_not_implemented_error_handler(app: FastAPI):
    async def not_implemented_error_handler(request: Request, exc: NotImplementedError):
        raise NotImplementedEndpointError()

    app.exception_handlers[NotImplementedError] = not_implemented_error_handler


def bind_error_handlers(app: FastAPI):
    bind_error_handler(app)
    bind_validattion_error_handler(app)
    bind_not_implemented_error_handler(app)
