from common_schemas.schemas.communication.base.admin_name import AdminName
from common_schemas.schemas.communication.base.company_name import CompanyName


class AdminWelcomeKit(
  CompanyName,  # company_name -> Business
  AdminName,  # admin_name -> ActionUser
):
  pass
