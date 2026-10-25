from fastapi import FastAPI

from .error_middleware import ErrorMiddleware


def bind_middleware(app: FastAPI):
    app.add_middleware(ErrorMiddleware)
