from dataclasses import dataclass, field

from common_schemas.schemas.communication.v1.email_request import EmailRequest
from common_schemas.schemas.communication.v1.emails.benefit_reminder import BenefitReminder
from common_schemas.schemas.communication.v1.emails.company_recognition import CompanyRecognition
from common_schemas.schemas.communication.v1.emails.company_reminder import CompanyNameUserName
from common_schemas.schemas.communication.v1.emails.employee_one_time_payment import EmployeeOneTimePayment
from common_schemas.schemas.communication.v1.emails.employee_update import EmployeeUpdateBenefit
from common_schemas.schemas.communication.v1.emails.employee_welcome_kit import EmployeeWelcomeKit
from integrations import IntegrationTypeEnum as T
from integrations.externals.mailgun_api import MailgunAPI
from integrations.integration_factory import IntegrationFactory as Factory

from communication_api.config import api_config


@dataclass
class EmployeeEmailService:
  mailgun_api: MailgunAPI = field(default_factory=lambda: Factory.create(T.MAILGUN))

  async def send_employee_welcome_kit(self, email_params: EmailRequest, email_data: EmployeeWelcomeKit):
    template_name = (
      api_config.template._employee_flexible_welcome_kit
      if email_data.is_flexible
      else api_config.template.employee_preset_welcome_kit
    )
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{email_data.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or f"Welcome to frankcompany, {email_data.user_name}!"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_benefit_reminder(self, email_params: EmailRequest, email_data: BenefitReminder):
    template_name = api_config.template._benefit_reminder
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or "Good news! Your benefit is here 🎉"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_reminder_benefit(self, email_params: EmailRequest, email_data: BenefitReminder):
    template_name = api_config.template._employee_reminder_benefit_use_name
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = (
      email_params.subject or f"Hey, {email_data.user_name}! Your benefit is available! Learn how to use it"
    )

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_one_time_payment_received(
    self,
    email_params: EmailRequest,
    email_data: EmployeeOneTimePayment,
  ):
    template_name = api_config.template._employee_one_payment_received
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = (
      email_params.subject or f"We appreciate you, {email_data.user_name}! Here's a bonus for your effort 🫶"
    )

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_welcome_kit_one_time(
    self,
    email_params: EmailRequest,
    email_data: EmployeeWelcomeKit,
  ):
    template_name = api_config.template._employee_one_time_welcome_kit
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or f"Welcome to frankcompany, {email_data.user_name}!"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_update_benefit(self, email_params: EmailRequest, email_data: EmployeeUpdateBenefit):
    template_name = (
      api_config.template._employee_update_benefit_flexible_details_name
      if email_data.is_flexible
      else api_config.template._employee_update_benefit_preset_details_name
    )
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{email_data.amount:,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or f"Your Benefits Are Changing, {email_data.user_name} See How It Affects You"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_reimbursement(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._employee_reimbursement
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or f"Your company gave you this reimbursement, {email_data.user_name}"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_employee_recognition(self, email_params: EmailRequest, email_data: CompanyRecognition):
    template_name = api_config.template._employee_recognition
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or "Welcome to frankcompany!"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      bcc=email_params.bcc,
      template_name=template_name,
      template_params=template_params,
    )
