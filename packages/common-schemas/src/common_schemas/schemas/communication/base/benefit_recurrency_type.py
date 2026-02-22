from pydantic import Field

from common_schemas.base_schema import BaseSchema
from common_schemas.enums.calendar.interval_type import IntervalType


class BenefitRecurrencyType(BaseSchema):
  benefits_recurrency_type: IntervalType = Field(serialization_alias="RecurrencyType", examples=[IntervalType.MONTHS])
