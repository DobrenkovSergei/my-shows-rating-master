import os
from enum import Enum
from functools import cached_property
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, PostgresDsn

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')


class EnvType(str, Enum):
    LOCAL = 'local'
    STAGE = 'stage'
    PROD = 'prod'


class Settings(BaseModel):
    PROJECT_NAME: str
    ENV: EnvType

    TIME_ZONE: str = 'Europe/Moscow'

    API_PATH_PREFIX: str = '/api'

    PORT: int
    USE_CORS_ORIGINS: bool = True
    CORS_ORIGINS_STRING: str

    POSTGRES_DSN: PostgresDsn

    @cached_property
    def CORS_ORIGINS(self) -> list[str]:
        return self.CORS_ORIGINS_STRING.split()


settings = Settings.model_validate(os.environ)


def env_bound[T](prod_value: T, local_value: T, stage_value: T | None = None) -> T:
    map = {
        EnvType.PROD: prod_value,
        EnvType.LOCAL: local_value,
        EnvType.STAGE: stage_value or prod_value,
    }

    return map[settings.ENV]
