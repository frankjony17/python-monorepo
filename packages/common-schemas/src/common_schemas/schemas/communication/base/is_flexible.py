from pydantic import Field

from common_schemas.base_schema import BaseSchema


class IsFlexible(BaseSchema):
  is_flexible: bool = Field(description="Is the benefit flexible?", examples=[True])
