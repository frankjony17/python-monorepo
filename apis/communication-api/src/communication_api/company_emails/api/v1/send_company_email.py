from decimal import Decimal

from common_api.utils import get_attachments_not_required
from common_schemas.schemas.common.responses import SuccessResponse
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
from fastapi import APIRouter, Depends, Form, Path, UploadFile

from communication_api.dependencies import CompanyEmailServiceDependency

router = APIRouter()


@router.post("/admin-welcome-kit/{email}", response_model=SuccessResponse)
async def send_admin_welcome_kit(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="admin email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  admin_name: str = Form(..., description="Admin name", examples=["John Michael Osbourne"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = AdminWelcomeKit(
    company_name=company_name,
    admin_name=admin_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_admin_welcome_kit(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/company-welcome-kit/{email}")
async def send_company_welcome_kit(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyWelcomeKit(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_company_welcome_kit(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/enrollment-invoice/{email}")
async def send_enrollment_invoice(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="admin email address"),
  # Parameters
  user: str = Form(..., description="User name", examples=["John Smith"]),
  business: str = Form(..., description="Company name", examples=["Sample Company"]),
  invoice_due_date: str = Form(..., description="Invoice due date", examples=["2025-12-31T23:59:59Z"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
):
  email_data = EnrollmentInvoice(
    company_name=business,
    user_name=user,
    invoice_due_date=invoice_due_date,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_enrollment_invoice(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/payment-reminder/{email}")
async def send_payment_reminder(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="admin email address"),
  # Parameters
  user: str = Form(..., description="User name", examples=["John Smith"]),
  enrollment_name: str = Form(..., description="Enrollment name", examples=["Sample Enrollment"]),
  action_date: str = Form(..., description="Action date", examples=["2025-12-31T23:59:59Z"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = PaymentReminder(
    user_name=user,
    enrollment_name=enrollment_name,
    action_date=action_date,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_payment_reminder(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/invoice-due/{email}")
async def send_invoice_due(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="admin email address"),
  # Parameters
  user: str = Form(..., description="User name", examples=["John Smith"]),
  enrollment_name: str = Form(..., description="Enrollment name", examples=["Sample Enrollment"]),
  due_date: str = Form(..., description="Due date", examples=["2025-12-31T23:59:59Z"]),
  business: str = Form(..., description="Business", examples=["Sample Company"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = InvoiceDue(
    user_name=user,
    enrollment_name=enrollment_name,
    template_date=due_date,
    company_name=business,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_invoice_due(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/company-support-ticket-received/{email}")
async def send_company_support_ticket_received(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  template_subject: str = Form(..., description="Template subject"),
  template_user_message: str = Form(..., description="Template subject"),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanySupportTicket(
    subject=template_subject,
    user_message=template_user_message,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_company_support_ticket_received_email(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/company-enrollment-review/{email}")
async def send_company_enrollment_review(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  amount: Decimal = Form(..., description="Amount value", examples=[100.0]),
  date: str = Form(..., description="Date", examples=["2025-12-31T23:59:59Z"]),
  employees: int = Form(..., description="Number of employees", examples=[10]),
  enrollment: str = Form(..., description="Enrollment name", examples=["Enrollment Name"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyEnrollmentReview(
    amount=amount,
    company_name=company_name,
    template_date=date,
    employees=employees,
    enrollment_name=enrollment,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_company_enrollment_review(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/business-benefit-payday/{email}")
async def send_business_benefit_payday(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  enrollment_name: str = Form(..., description="Enrollment name", examples=["My Enrollment Name"]),
  action_date: str = Form(..., description="Action date", examples=["2025-12-31T23:59:59Z"]),
  amount: Decimal = Form(..., description="Amount value", examples=[100.0]),
  employees: int = Form(..., description="Number of employees", examples=[10]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = BusinessBenefitPayday(
    action_date=action_date,
    amount=amount,
    company_name=company_name,
    employees=employees,
    enrollment_name=enrollment_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_business_benefit_payday(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/company-reminder-enroll/{email}")
async def company_reminder_enroll(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyNameUserName(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.company_reminder_enroll(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/company-reminder-employees/{email}")
async def send_company_reminder_employees(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyNameUserName(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_company_reminder_employees(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/shareholder-verification/{email}")
async def send_shareholder_verification(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="admin email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyNameUserName(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_shareholder_verification(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/relationship-person-onboarding/{email}")
async def send_relationship_person_onboarding(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="relationship person email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default_factory=list, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyNameUserName(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_relationship_person_onboarding(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/business-tax-report/{email}")
async def send_business_tax_report(
  service: CompanyEmailServiceDependency,
  email: str = Path(..., description="accountant email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  user_name: str = Form(..., description="User name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default_factory=list, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyNameUserName(
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_business_tax_report(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")
