from decimal import Decimal

from common_api.utils import get_attachments_not_required
from common_schemas.enums.calendar.interval_type import IntervalType
from common_schemas.schemas.common.responses import SuccessResponse
from common_schemas.schemas.communication.v1.email_request import EmailRequest
from common_schemas.schemas.communication.v1.emails.benefit_reminder import BenefitReminder
from common_schemas.schemas.communication.v1.emails.company_recognition import CompanyRecognition
from common_schemas.schemas.communication.v1.emails.company_reminder import CompanyNameUserName
from common_schemas.schemas.communication.v1.emails.employee_one_time_payment import EmployeeOneTimePayment
from common_schemas.schemas.communication.v1.emails.employee_update import EmployeeUpdateBenefit
from common_schemas.schemas.communication.v1.emails.employee_welcome_kit import EmployeeWelcomeKit
from fastapi import APIRouter, Depends, Form, Path, UploadFile
from pydantic import HttpUrl

from communication_api.config import api_config
from communication_api.dependencies import EmployeeEmailServiceDependency

router = APIRouter()


@router.post("/employee-welcome-kit/{email}")
async def send_employee_welcome_kit(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Employee correspondence email address"),
  # Parameters
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  employee_name: str = Form(..., description="Employee name", examples=["John Doe"]),
  benefits_amount: Decimal = Form(..., description="Benefits amount", examples=[100.0]),
  benefits_payment_recurrency_type: IntervalType = Form(
    ..., description="Recurrency type of the benefit", examples=[IntervalType.MONTHS]
  ),
  benefits_payment_recurrency_value: int = Form(..., description="Recurrency value of the benefit", examples=[1]),
  benefits_first_payment_day: str = Form(
    ..., description="First payment day of the benefit", examples=["2022-12-31T23:59:59Z"]
  ),
  is_flexible: bool = Form(..., description="Is the benefit flexible?", examples=[True]),
  employee_sign_up_link: HttpUrl = Form(
    description="Employee sign up link", examples=["https://frankcompany.com/enroll"]
  ),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = EmployeeWelcomeKit(
    user_name=employee_name,
    company_name=company_name,
    amount=benefits_amount,
    benefits_recurrency_type=benefits_payment_recurrency_type,
    benefits_recurrency_value=benefits_payment_recurrency_value,
    template_date=benefits_first_payment_day,
    currency_symbol=api_config.config.currency_symbol,
    is_flexible=is_flexible,
    employee_sign_up_link=employee_sign_up_link,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_employee_welcome_kit(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/benefit-reminder/{email}")
async def send_benefit_reminder(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="employee email address"),
  # Parameters
  user_name: str = Form(..., description="Employee name", examples=["John Doe"]),
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  amount: Decimal = Form(..., description="Benefit amount", examples=[100.0]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = BenefitReminder(
    user_name=user_name,
    company_name=company_name,
    amount=amount,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_benefit_reminder(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-benefit-reminder/{email}")
async def send_employee_benefit_reminder(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  user_name: str = Form(description="Employee name", examples=["John Doe"]),
  amount: Decimal = Form(description="Benefit amount", examples=[100.0]),
  company_name: str = Form(description="Company name", examples=["Sample Company"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = BenefitReminder(
    amount=amount,
    company_name=company_name,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_employee_reminder_benefit(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-one-time-payment-received/{email}")
async def send_employee_one_time_payment_received(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  amount: Decimal = Form(description="Benefit amount", examples=[100.0]),
  company_name: str = Form(description="Company name", examples=["Sample Company"]),
  date: str = Form(description="Calendar date", examples=["2025-02-24T23:59:59Z"]),
  user_name: str = Form(description="Employee name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = EmployeeOneTimePayment(
    amount=amount,
    company_name=company_name,
    template_date=date,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_employee_one_time_payment_received(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-welcome-kit-one-time-payment/{email}")
async def send_employee_welcome_kit_one_time_payment(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Company correspondence email address"),
  # Parameters
  amount: Decimal = Form(..., description="Benefit amount", examples=[100.0]),
  company_name: str = Form(..., description="Company name", examples=["Sample Company"]),
  date: str = Form(..., description="Calendar date", examples=["2025-02-24T23:59:59Z"]),
  user_name: str = Form(..., description="Employee name", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] = Form(default_factory=list, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = EmployeeWelcomeKit(
    amount=amount,
    company_name=company_name,
    template_date=date,
    user_name=user_name,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc,
    attachments=attachments,
  )

  await service.send_employee_welcome_kit_one_time(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-update-benefit/{email}")
async def send_employee_update_benefit(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Employee correspondence email address"),
  # Parameters
  amount: Decimal = Form(description="Amount", examples=[100.0]),
  company_name: str = Form(description="Business", examples=["Sample Company"]),
  date: str = Form(description="Date", examples=["2025-02-24"]),
  benefits_recurrency_type: IntervalType = Form(
    description="RecurrencyType",
    examples=[IntervalType.MONTHS],
  ),
  benefits_recurrency_value: int = Form(description="RecurrencyValue", examples=[1]),
  is_flexible: bool = Form(description="IsFlexible", examples=[True]),
  user_name: str = Form(description="User", examples=["John Doe"]),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = EmployeeUpdateBenefit(
    amount=amount,
    company_name=company_name,
    template_date=date,
    is_flexible=is_flexible,
    user_name=user_name,
    benefits_recurrency_value=benefits_recurrency_value,
    benefits_recurrency_type=benefits_recurrency_type,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_employee_update_benefit(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-reimbursement/{email}")
async def send_employee_reimbursement(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Employee correspondence email address"),
  # Parameters
  company_name: str = Form(description="Business", examples=["Sample Company"]),
  user_name: str = Form(description="User", examples=["John Doe"]),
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

  await service.send_employee_reimbursement(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")


@router.post("/employee-recognition/{email}")
async def send_employee_recognition(
  service: EmployeeEmailServiceDependency,
  email: str = Path(..., description="Employee correspondence email address"),
  # Parameters
  company_name: str = Form(description="Business", examples=["Sample Company"]),
  user_name: str = Form(description="User", examples=["John Doe"]),
  amount: Decimal = Form(description="Amount", examples=[100.0]),
  message_title: str = Form(description="Message title", examples=["This is a recognition message"]),
  message_content: str = Form(description="Message content", examples=["This is a recognition message"]),
  next_payday: str = Form(description="Next payday", examples=["2025-02-24T23:59:59Z"]),
  recognition_categories: list[str] = Form(
    description="Recognition categories", examples=["Reward, Education, Training, etc."]
  ),
  # Optional Parameters
  subject: str | None = Form(default=None, description="Email subject line"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = CompanyRecognition(
    company_name=company_name,
    user_name=user_name,
    amount=amount,
    message_title=message_title,
    message_content=message_content,
    next_payday=next_payday,
    recognition_categories=recognition_categories,
  )
  email_params = EmailRequest(
    recipients=[email],
    subject=subject,
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_employee_recognition(email_params=email_params, email_data=email_data)
  return SuccessResponse(message="Email sent successfully")
