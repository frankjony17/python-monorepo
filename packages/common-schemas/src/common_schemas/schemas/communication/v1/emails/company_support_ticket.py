from pydantic import Field

from common_schemas.base_schema import BaseSchema


class CompanySupportTicket(BaseSchema):
  subject: str = Field(..., max_length=128)
  user_message: str = Field(..., max_length=2500)
