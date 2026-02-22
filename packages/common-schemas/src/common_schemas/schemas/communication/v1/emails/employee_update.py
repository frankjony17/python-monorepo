from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.benefit_recurrency_type import BenefitRecurrencyType
from common_schemas.schemas.communication.base.benefit_recurrency_value import BenefitRecurrencyValue
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.is_flexible import IsFlexible
from common_schemas.schemas.communication.base.template_date import TemplateDate
from common_schemas.schemas.communication.base.user_name import UserName


class EmployeeUpdateBenefit(
  BenefitAmount,  # amount -> Amount
  CompanyName,  # company_name -> Business
  TemplateDate,  # date -> Date
  BenefitRecurrencyType,  # benefits_recurrency_type -> RecurrencyType
  BenefitRecurrencyValue,  # benefits_recurrency_value -> RecurrencyValue
  IsFlexible,  # is_flexible -> IsFlexible
  UserName,  # user_name -> User
):
  pass
