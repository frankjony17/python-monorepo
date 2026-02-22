from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.user_name import UserName


class BenefitReminder(
  UserName,  # user_name -> User
  BenefitAmount,  # amount -> Amount
  CompanyName,  # company_name -> Business
):
  pass
