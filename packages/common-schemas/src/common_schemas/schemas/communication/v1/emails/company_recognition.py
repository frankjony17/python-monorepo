from pydantic import Field

from common_schemas.schemas.communication.base.benefit_amount import BenefitAmount
from common_schemas.schemas.communication.base.company_name import CompanyName
from common_schemas.schemas.communication.base.user_name import UserName


class CompanyRecognition(
  CompanyName,  # company_name -> Business
  UserName,  # user_name -> User
  BenefitAmount,  # amount -> Amount
):
  message_content: str = Field(serialization_alias="MessageContent", examples=["This is a recognition message"])
  message_title: str = Field(serialization_alias="MessageTitle", examples=["This is a recognition message"])
  next_payday: str = Field(serialization_alias="NextPayday", examples=["2025-02-24T23:59:59Z"])
  recognition_categories: list[str] = Field(
    serialization_alias="RecognitionCategories", examples=["Reward, Education, Training, etc."]
  )
