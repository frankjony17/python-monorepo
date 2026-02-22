from pydantic import Field

from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.user_name import UserName


class EnrollmentInvoice(
  UserName,  # user_name -> User
  CompanyName,  # company_name -> Business
):
  invoice_due_date: str = Field(examples=["2025-12-31T23:59:59Z"])
