from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Sign(Base):
    __tablename__ = "signs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    concept: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    malayalam_text: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    english_gloss: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    video_path: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    category: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )