from decimal import Decimal

from pydantic import Field

from common_schemas.base_schema import BaseSchema


class BenefitAmount(BaseSchema):
  amount: Decimal = Field(
    description="Amount of the benefit item, bundle or enrollment", serialization_alias="Amount", examples=[100.0]
  )
