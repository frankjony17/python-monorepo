from __future__ import annotations

from pydantic import BaseModel, Field, model_validator

from common_schemas.enums.sort_key import SortKey
from common_schemas.enums.sort_order import SortOrder


class SortQuery(BaseModel):
  allowed_sort_keys: list[SortKey] = Field(
    default_factory=lambda: [SortKey.CREATED_AT, SortKey.UPDATED_AT],
    exclude=True,
    description="Allowed sort keys for this endpoint",
  )
  sort_order: SortOrder = Field(
    SortOrder.DESC,
    description="Order of the items listed",
  )
  sort_key: SortKey = Field(
    SortKey.CREATED_AT,
    description="Field used for sorting",
  )

  @model_validator(mode="after")
  def validate_sort_key(self):
    if self.sort_key not in self.allowed_sort_keys:
      allowed_keys_str = ", ".join([key.value for key in self.allowed_sort_keys])
      raise ValueError(f"Invalid sort_key '{self.sort_key}'. Allowed values: {allowed_keys_str}.")
    else:
      self.sort_key = SortKey(self.sort_key)
    return self
