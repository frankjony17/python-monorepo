from common_schemas.schemas.communication.base.action_date import ActionDate
from common_schemas.schemas.communication.base.enrollment_name import EnrollmentName
from common_schemas.schemas.communication.base.user_name import UserName


class PaymentReminder(
  UserName,  # user_name -> User
  EnrollmentName,  # enrollment_name -> Enrollment
  ActionDate,  # action_date -> ActionDate
):
  pass
