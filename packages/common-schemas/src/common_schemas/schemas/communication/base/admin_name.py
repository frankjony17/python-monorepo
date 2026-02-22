from pydantic import Field

from common_schemas.base_schema import BaseSchema


class AdminName(BaseSchema):
  admin_name: str | None = Field(
    description="The name of the admin, can be user, customer or employee",
    serialization_alias="ActionUser",
    examples=["John Michael Osbourne"],
  )
