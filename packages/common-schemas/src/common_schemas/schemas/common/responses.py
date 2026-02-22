from pydantic import Field

from common_schemas.base_schema import BaseSchema


class SuccessResponse(BaseSchema):
  message: str = Field(description="Successfully operation performed")
