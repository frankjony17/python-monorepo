from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.enrollment_name import EnrollmentName
from common_schemas.schemas.communication.base.template_date import TemplateDate
from common_schemas.schemas.communication.base.user_name import UserName


class InvoiceDue(
  UserName,  # user_name -> User
  EnrollmentName,  # enrollment_name -> Enrollment
  TemplateDate,  # template_date -> Date
  CompanyName,  # company_name -> Business
):
  pass
