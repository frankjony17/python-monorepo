from pydantic import Field

from common_schemas.base_schema import BaseSchema


class BenefitRecurrencyValue(BaseSchema):
  """
  This schema is used to define the value of the benefit recurrence.

  Example:
    - If the benefit is paid daily, the value is 1.
    - If the benefit is paid weekly, the value is 2.
    - If the benefit is paid monthly, the value is 3.
  """

  benefits_recurrency_value: int = Field(serialization_alias="RecurrencyValue", examples=[1])
