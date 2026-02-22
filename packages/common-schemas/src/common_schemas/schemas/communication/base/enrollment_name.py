from pydantic import Field

from common_schemas.base_schema import BaseSchema


class EnrollmentName(BaseSchema):
  enrollment_name: str = Field(
    description="The enrollment name", serialization_alias="Enrollment", examples=["Employee Enrollment"]
  )
