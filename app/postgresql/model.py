from typing import Any, Optional, Sequence, cast

from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm.collections import InstrumentedList


class Model(DeclarativeBase):
    def __repr__(self) -> str:
        pk_string = f'*no pk*'
        for col in self.__table__.columns:
            if col.primary_key:
                pk_string = f'{col.name}={getattr(self, col.name)}'

        return f'<{self.__class__.__name__} {pk_string}>'

    def to_dict(
        self,
        exclude_keys: Optional[Sequence[str]] = None,
        exclude_values: Optional[Sequence[Any]] = None,
    ) -> dict[str, Any]:
        data = self.__dict__
        data.pop('_sa_instance_state', None)

        for key, value in data.items():
            if exclude_keys and key in exclude_keys:
                continue

            if exclude_values and value in exclude_values:
                continue

            if type(value) is InstrumentedList:
                rel_items = cast(InstrumentedList[Model], value)
                data[key] = [rel_item.to_dict(exclude_values=(self,)) for rel_item in rel_items]

            elif issubclass(type(value), Model):
                data[key] = value.to_dict()

        return data
