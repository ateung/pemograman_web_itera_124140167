from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer

from .meta import Base


def utc_now():
    """Mengambil waktu saat ini dengan zona waktu UTC."""
    return datetime.now(timezone.utc)


class BaseModel(Base):
    """Kolom dasar yang digunakan bersama oleh model aplikasi."""

    __abstract__ = True

    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(
        DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False
    )
