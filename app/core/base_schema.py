from typing import Any, Sequence, Type, TypeVar

from pydantic import BaseModel

from app.postgresql.model import Model as OrmBaseModel

BaseSchemaType = TypeVar('BaseSchemaType', bound='BaseSchema')


class BaseSchema(BaseModel):
    @classmethod
    def parse_scalar(
        cls: Type[BaseSchemaType], item: OrmBaseModel, **extra_kwargs: Any
    ) -> BaseSchemaType:
        return cls.model_validate({**item.to_dict(), **extra_kwargs})

    @classmethod
    def parse_scalars(
        cls: Type[BaseSchemaType], items: Sequence[OrmBaseModel], **extra_kwargs: Any
    ) -> Sequence[BaseSchemaType]:
        return [cls.parse_scalar(item, **extra_kwargs) for item in items]
