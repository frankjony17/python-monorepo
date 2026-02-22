from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, MappedAsDataclass, mapped_column


class VersionMixin(MappedAsDataclass):
  version: Mapped[int] = mapped_column(Integer, nullable=False, default=1, init=False)
