from datetime import UTC, datetime

from sqlalchemy.orm import Mapped, MappedAsDataclass, mapped_column


class SoftDeleteMixin(MappedAsDataclass):
  deleted_at: Mapped[datetime | None] = mapped_column(
    nullable=True,
    default=None,
    init=False,
  )

  def soft_delete(self) -> None:
    self.deleted_at = datetime.now(UTC)

  def restore(self) -> None:
    self.deleted_at = None

  @property
  def is_deleted(self) -> bool:
    return self.deleted_at is not None
