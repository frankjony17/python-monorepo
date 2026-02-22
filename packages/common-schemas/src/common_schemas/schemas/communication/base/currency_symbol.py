from pydantic import Field

from common_schemas.base_schema import BaseSchema


class CurrencySymbol(BaseSchema):
  currency_symbol: str = Field(description="The currency symbol from the country", examples=["$"])
