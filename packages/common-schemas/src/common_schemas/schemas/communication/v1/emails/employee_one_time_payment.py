from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.template_date import TemplateDate
from common_schemas.schemas.communication.base.user_name import UserName


class EmployeeOneTimePayment(
  BenefitAmount,  # amount -> Amount
  CompanyName,  # company_name -> Business
  TemplateDate,  # date -> Date
  UserName,  # user_name -> User
):
  pass
