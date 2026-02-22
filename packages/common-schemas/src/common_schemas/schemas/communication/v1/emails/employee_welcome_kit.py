from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.benefit_recurrency_type import BenefitRecurrencyType
from common_schemas.schemas.communication.base.benefit_recurrency_value import BenefitRecurrencyValue
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.currency_symbol import CurrencySymbol
from common_schemas.schemas.communication.base.employee_singup_link import EmployeeSingUpLink
from common_schemas.schemas.communication.base.is_flexible import IsFlexible
from common_schemas.schemas.communication.base.template_date import TemplateDate
from common_schemas.schemas.communication.base.user_name import UserName


class EmployeeWelcomeKit(
  UserName,  # user_name -> User
  CompanyName,  # company_name -> Business
  BenefitAmount,  # amount -> Amount
  BenefitRecurrencyType,  # benefits_payment_recurrency_type -> RecurrencyType
  BenefitRecurrencyValue,  # benefits_payment_recurrency_value -> RecurrencyValue
  TemplateDate,  # date -> Date
  CurrencySymbol,  # currency_symbol -> CurrencySymbol
  IsFlexible,  # is_flexible -> IsFlexible
  EmployeeSingUpLink,  # employee_sign_up_link -> EmployeeSignUpLink
):
  pass
