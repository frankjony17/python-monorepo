from datetime import datetime

from pydantic import Field, field_validator

from common_schemas.base_schema import BaseSchema


class TemplateDate(BaseSchema):
  """
  The date used in the template.

  Returns the date in the format of "Month Day, Year"
  Example: "December 31, 2025"
  """

  template_date: str = Field(
    description="The date used in the template, can be for the first payment day or the date of the enrollment, etc",
    serialization_alias="Date",
    examples=["2025-12-31T23:59:59Z"],
  )

  @field_validator("template_date", mode="before")
  @classmethod
  def parse_dates(cls, v: str) -> str:
    """Parse and format the date."""
    return datetime.fromisoformat(v.replace("Z", "+00:00")).strftime("%B %d, %Y")
