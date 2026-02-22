from pydantic import Field, HttpUrl

from common_schemas.base_schema import BaseSchema


class EmployeeSingUpLink(BaseSchema):
  employee_sign_up_link: HttpUrl = Field(
    description="The link to the employee sign up page", examples=["https://signup.com/signup"]
  )
