from pydantic import Field

from common_schemas.base_schema import BaseSchema


class CompanyName(BaseSchema):
  company_name: str = Field(
    description="The company name used in the template (Company name)",
    serialization_alias="Business",
    examples=["frankcompany"],
  )
