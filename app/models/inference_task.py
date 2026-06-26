from sqlalchemy import ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, IdMixin, TimestampMixin


class InferenceTask(IdMixin, TimestampMixin, Base):
    __tablename__ = "inference_tasks"

    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), index=True)
    model_registry_id: Mapped[int] = mapped_column(
        ForeignKey("model_registries.id"),
        index=True,
        nullable=False,
    )
    task_key: Mapped[str] = mapped_column(String(128), unique=True, index=True, nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="pending", index=True, nullable=False)
    input_payload: Mapped[dict | None] = mapped_column(JSON)
    output_payload: Mapped[dict | None] = mapped_column(JSON)
    error_message: Mapped[str | None] = mapped_column(Text)

    user: Mapped["User | None"] = relationship(back_populates="inference_tasks")
    model: Mapped["ModelRegistry"] = relationship(back_populates="inference_tasks")
    traces: Mapped[list["TaskTrace"]] = relationship(
        back_populates="task",
        cascade="all, delete-orphan",
    )
