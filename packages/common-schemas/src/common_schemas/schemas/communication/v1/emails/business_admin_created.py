from common_schemas.schemas.communication.base.admin_name import AdminName
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.user_name import UserName


class BusinessAdminCreated(
  CompanyName,  # company_name -> Business
  UserName,  # user_name -> User
  AdminName,  # admin_name -> ActionUser
):
  pass
