from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field, model_validator

from common_schemas.validators.conversors import convert_to_unix


class CreatedAtFilter(BaseModel):
  created_at_gt: float | int | str | None = Field(
    None,
    description="Minimum datetime to filter by (exclusive). "
    "Date and time in ISO 8601 format (YYYY-MM-DDThh:mm:ss.sssZ).",
    examples=[datetime.now(tz=UTC)],
    serialization_alias="gt",
  )
  created_at_gte: float | int | str | None = Field(
    None,
    description="Minimum datetime to filter by (inclusive). "
    "Date and time in ISO 8601 format (YYYY-MM-DDThh:mm:ss.sssZ).",
    examples=[datetime.now(tz=UTC)],
    serialization_alias="gte",
  )
  created_at_lt: float | int | str | None = Field(
    None,
    description="Maximum datetime to filter by (exclusive). "
    "Date and time in ISO 8601 format (YYYY-MM-DDThh:mm:ss.sssZ).",
    examples=[datetime.now(tz=UTC)],
    serialization_alias="lt",
  )
  created_at_lte: float | int | str | None = Field(
    None,
    description="Maximum datetime to filter by (inclusive). "
    "Date and time in ISO 8601 format (YYYY-MM-DDThh:mm:ss.sssZ).",
    examples=[datetime.now(tz=UTC)],
    serialization_alias="lte",
  )

  @model_validator(mode="before")
  @classmethod
  def validate_and_convert(cls, values: Any) -> Any:
    """
    Convert datetime inputs to Unix timestamps.
    """
    for field in ["created_at_gt", "created_at_gte", "created_at_lt", "created_at_lte"]:
      if field in values:
        values[field] = convert_to_unix(values[field])
    return values
