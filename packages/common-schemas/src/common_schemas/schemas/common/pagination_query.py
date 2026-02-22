from __future__ import annotations

from pydantic import BaseModel, Field


class PaginationQuery(BaseModel):
  skip: int = Field(
    0,
    description="Number of items to skip at the beginning of the list",
    ge=0,
    le=1000000,
  )
  limit: int = Field(
    10,
    description="Maximum number of items to be returned at the same time",
    ge=0,
    le=100,
  )
