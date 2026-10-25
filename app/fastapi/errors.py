from typing import Any

from fastapi import status


class ApiError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error: str = 'unexpected error'

    def __init__(self, detail: dict[str, Any] | None = None) -> None:
        self.detail = detail


class BadRequestError(ApiError):
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY


class ObjectAlreadyExistsError(BadRequestError):
    error = 'object already exists'


class InternalServerError(ApiError):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR


class UnauthorizedError(ApiError):
    status_code = status.HTTP_401_UNAUTHORIZED


class ForbiddenError(ApiError):
    status_code = status.HTTP_403_FORBIDDEN


class ObjectNotFoundError(ApiError):
    status_code = status.HTTP_404_NOT_FOUND
    error = 'object not found'


class RelatedObjectNotFoundError(ApiError):
    status_code = status.HTTP_404_NOT_FOUND
    error = 'related object not found'


class NotImplementedEndpointError(ApiError):
    status_code = status.HTTP_501_NOT_IMPLEMENTED
    error = 'functionality not implemented'
