from pydantic import Field

from common_schemas.base_schema import BaseSchema


class UserName(BaseSchema):
  user_name: str = Field(
    description="The name of the user, customer or employee", serialization_alias="User", examples=["John Doe"]
  )
