from dataclasses import dataclass, field
from decimal import Decimal

from common_schemas.schemas.communication.v1.email_request import EmailRequest
from common_schemas.schemas.communication.v1.emails.admin_welcome_kit import AdminWelcomeKit
from common_schemas.schemas.communication.v1.emails.business_benefit_payday import BusinessBenefitPayday
from common_schemas.schemas.communication.v1.emails.company_enrollmen_review import CompanyEnrollmentReview
from common_schemas.schemas.communication.v1.emails.company_reminder import CompanyNameUserName
from common_schemas.schemas.communication.v1.emails.company_support_ticket import CompanySupportTicket
from common_schemas.schemas.communication.v1.emails.company_welcome_kit import CompanyWelcomeKit
from common_schemas.schemas.communication.v1.emails.enrollment_invoice import EnrollmentInvoice
from common_schemas.schemas.communication.v1.emails.invoice_due import InvoiceDue
from common_schemas.schemas.communication.v1.emails.payment_reminder import PaymentReminder
from integrations import IntegrationTypeEnum as T
from integrations.externals.mailgun_api import MailgunAPI
from integrations.integration_factory import IntegrationFactory as Factory

from communication_api.config import api_config


@dataclass
class CompanyEmailService:
  mailgun_api: MailgunAPI = field(default_factory=lambda: Factory.create(T.MAILGUN))

  async def send_admin_welcome_kit(self, email_params: EmailRequest, email_data: AdminWelcomeKit):
    template_name = api_config.template._admin_welcome_kit
    template_params = email_data.model_dump(mode="json", by_alias=True, exclude_none=True)
    # Subject is by default None
    subject_line = email_params.subject or "Welcome to frankcompany - Your New Benefits Platform"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      template_name=template_name,
      subject=subject_line,
      cc=email_params.cc,
      attachments=email_params.attachments,
      template_params=template_params,
    )

  async def send_company_welcome_kit(self, email_params: EmailRequest, email_data: CompanyWelcomeKit):
    template_name = api_config.template._business_created_name
    template_params = email_data.model_dump(mode="json", by_alias=True, exclude_none=True)
    # Subject is by default None
    subject_line = email_params.subject or "Welcome to frankcompany, " + email_data.company_name

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      template_name=template_name,
      subject=subject_line,
      cc=email_params.cc,
      attachments=email_params.attachments,
      template_params=template_params,
    )

  async def send_enrollment_invoice(self, email_params: EmailRequest, email_data: EnrollmentInvoice):
    template_name = api_config.template._enrollment_invoice
    template_params = email_data.model_dump(mode="json", by_alias=True, exclude_none=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Payment Needed for Enrollment"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      template_name=template_name,
      subject=subject_line,
      cc=email_params.cc,
      attachments=email_params.attachments,
      template_params=template_params,
    )

  async def send_payment_reminder(self, email_params: EmailRequest, email_data: PaymentReminder):
    template_name = api_config.template._payment_reminder
    template_params = email_data.model_dump(mode="json", by_alias=True, exclude_none=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Pending Payment for Invoice"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      template_name=template_name,
      subject=subject_line,
      cc=email_params.cc,
      attachments=email_params.attachments,
      template_params=template_params,
    )

  async def send_invoice_due(self, email_params: EmailRequest, email_data: InvoiceDue):
    template_name = api_config.template._invoice_due
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Pending Payment for Invoice"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_company_support_ticket_received_email(
    self, email_params: EmailRequest, email_data: CompanySupportTicket
  ):
    template_name = api_config.template._company_support_ticket_received_email
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or "Your support ticket was received"

    if email_params.bcc is None:
      email_params.bcc = []
      email_params.bcc.append(api_config.frankcompany.correspondence_email)

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      cc=email_params.cc,
      bcc=email_params.bcc,
      subject=subject_line,
      template_name=template_name,
      template_params=template_params,
      attachments=email_params.attachments,
    )

  async def send_company_enrollment_review(self, email_params: EmailRequest, email_data: CompanyEnrollmentReview):
    template_name = api_config.template._benefit_reminder
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{Decimal(template_params['Amount']):,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or f"Review your enrollment, {email_data.company_name}"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_business_benefit_payday(self, email_params: EmailRequest, email_data: BusinessBenefitPayday):
    template_name = api_config.template._business_benefit_payday_name
    template_params = email_data.model_dump(mode="json", by_alias=True)
    template_params["Amount"] = f"{api_config.config.currency_symbol}{Decimal(template_params['Amount']):,.2f}"
    # Subject is by default None
    subject_line = email_params.subject or f"Success! {email_data.company_name} benefits have been delivered"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def company_reminder_enroll(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._company_reminder_enroll_name
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or f"Time to enroll your employees, {email_data.company_name}"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_company_reminder_employees(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._company_reminder_employees_name
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or f"Register your employees, {email_data.company_name}"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_shareholder_verification(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._shareholder_verification
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Complete your onboarding"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_relationship_person_onboarding(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._relationship_person_onboarding
    template_params = email_data.model_dump(mode="json", by_alias=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Complete your onboarding"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )

  async def send_business_tax_report(self, email_params: EmailRequest, email_data: CompanyNameUserName):
    template_name = api_config.template._business_tax_report_name
    template_params = email_data.model_dump(mode="json", by_alias=True, exclude_none=True)
    # Subject is by default None
    subject_line = email_params.subject or "frankcompany | Your tax report is ready"

    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=subject_line,
      attachments=email_params.attachments,
      cc=email_params.cc,
      template_name=template_name,
      template_params=template_params,
    )
