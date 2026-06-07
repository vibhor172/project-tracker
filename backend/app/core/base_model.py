"""Declarative Base + id/created_at/updated_at mixin."""
from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from app.dependencies.utils import utcnow


class Base(DeclarativeBase):
    pass


class TimestampMixin:
    # Python-side defaults: values are set on the object at flush time, so they
    # are available immediately without an async refresh round-trip.
    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )
