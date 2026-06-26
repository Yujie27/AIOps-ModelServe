from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


class IdMixin:
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)


from app.models.inference_task import InferenceTask  # noqa: E402, F401
from app.models.model_registry import ModelRegistry  # noqa: E402, F401
from app.models.request_log import RequestLog  # noqa: E402, F401
from app.models.task_trace import TaskTrace  # noqa: E402, F401
from app.models.user import User  # noqa: E402, F401
