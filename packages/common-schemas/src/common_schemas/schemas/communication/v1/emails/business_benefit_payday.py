from common_schemas.schemas.communication.base.action_date import ActionDate
from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.enrollment_name import EnrollmentName
from common_schemas.schemas.communication.base.number_of_employees import NumberOfEmployees
from common_schemas.schemas.communication.base.user_name import UserName


class BusinessBenefitPayday(
  ActionDate,  # action_date -> ActionDate
  BenefitAmount,  # amount -> Amount
  CompanyName,  # company_name -> Business
  NumberOfEmployees,  # employees -> NumberOfEmployees
  EnrollmentName,  # enrollment_name -> Enrollment
  UserName,  # user_name -> User
):
  pass
