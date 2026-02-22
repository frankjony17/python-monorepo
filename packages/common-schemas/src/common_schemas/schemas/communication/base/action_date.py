from pydantic import Field

from common_schemas.base_schema import BaseSchema


class ActionDate(BaseSchema):
  action_date: str = Field(
    description="The action date used in the template",
    serialization_alias="ActionDate",
    examples=["2025-12-31T23:59:59Z"],
  )
