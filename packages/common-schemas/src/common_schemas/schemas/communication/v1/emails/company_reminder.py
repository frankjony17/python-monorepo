from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.user_name import UserName


class CompanyNameUserName(
  CompanyName,  # company_name -> Business
  UserName,  # user_name -> User
):
  pass
