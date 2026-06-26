from sqlalchemy import String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, IdMixin, TimestampMixin


class ModelRegistry(IdMixin, TimestampMixin, Base):
    __tablename__ = "model_registries"
    __table_args__ = (
        UniqueConstraint("name", "version", name="uq_model_registries_name_version"),
    )

    name: Mapped[str] = mapped_column(String(128), index=True, nullable=False)
    version: Mapped[str] = mapped_column(String(64), nullable=False)
    framework: Mapped[str | None] = mapped_column(String(64))
    artifact_uri: Mapped[str] = mapped_column(String(512), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(32), default="registered", nullable=False)

    inference_tasks: Mapped[list["InferenceTask"]] = relationship(back_populates="model")
