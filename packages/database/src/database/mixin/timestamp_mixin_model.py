from datetime import UTC, datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, MappedAsDataclass, mapped_column


class TimestampMixin(MappedAsDataclass):
  created_at: Mapped[datetime] = mapped_column(
    default_factory=lambda: datetime.now(UTC),
    nullable=False,
    server_default=func.CURRENT_TIMESTAMP(),
  )
  updated_at: Mapped[datetime] = mapped_column(
    default_factory=lambda: datetime.now(UTC),
    nullable=False,
    server_default=func.CURRENT_TIMESTAMP(),
    onupdate=func.CURRENT_TIMESTAMP(),
  )
