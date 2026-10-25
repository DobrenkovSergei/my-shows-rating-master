from sqlalchemy import CheckConstraint, Enum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import SeriesStatus
from app.postgresql.model import Model


class SeriesModel(Model):
    __tablename__ = 'series'
    __table_args__ = (CheckConstraint('rating BETWEEN 0 AND 10', name='rating_range'),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True)
    photo: Mapped[str | None] = mapped_column(String)
    rating: Mapped[int | None] = mapped_column(Integer)
    status: Mapped[SeriesStatus] = mapped_column(Enum(SeriesStatus))
    review: Mapped[str | None] = mapped_column(String)
