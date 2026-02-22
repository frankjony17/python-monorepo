from functools import lru_cache
from typing import Literal

from config.settings import Settings, get_settings
from pydantic import BaseModel, Field


class frankcompanySettings(BaseModel):
  name: str = Field("frankcompany", validation_alias="frankcompany_NAME")
  correspondence_email: str = Field("hello@gmail.com", validation_alias="frankcompany_CORRESPONDENCE_EMAIL")
  observability_email: str = Field(
    "frankcompany Observability <observability@gmail.com>", validation_alias="frankcompany_OBSERVABILITY_EMAIL"
  )


class EmailTemplateSettings(BaseModel):
  template_region: Literal["UK", "US"] = Field(default="UK")

  company_support_ticket_received_email: str = "help_page_and_email_to_help@frankcompany.place"
  employee_preset_welcome_kit: str = "customerbenefitonboardingpre"
  employee_flexible_welcome_kit: str = "customerbenefitonboardingflex"
  employee_one_time_welcome_kit: str = "customerbenefitonboardingotpre"
  employee_update_benefit_preset_details_name: str = "customerbenefitpresetupdate"
  employee_update_benefit_flexible_details_name: str = "customerbenefitflexibleupdate"
  employee_reimbursement: str = "customerbenefitreimbursement"
  employee_recognition: str = "recognitioncustom"
  admin_welcome_kit: str = "businessadminonboarding"
  business_admin_created_name: str = "businessbenefitadmincreated"
  enrollment_draft: str = "enrollment_draft_v1.0.1"
  enrollment_invoice: str = "businessbenefitinvoice"
  payment_reminder: str = "businessbenefitinvoicepaid"
  invoice_due: str = "businessreminderbenefitinvoicepastdue"
  benefit_reminder: str = "customerbenefitpayday"
  company_enrollment_review_name: str = "businessenrollmentreview"
  employee_reminder_benefit_use_name: str = "customerreminderbenefituse"
  employee_one_payment_received: str = "customernewbenefitotpre"
  business_benefit_payday_name: str = "businessbenefitpayday"
  company_reminder_enroll_name: str = "businessreminderenroll"
  company_reminder_employees_name: str = "businessreminderemployees"
  business_created: str = "businesscreated"
  shareholder_verification: str = "businessshareholderverification"
  relationship_person_onboarding: str = "businessrelationshiponboarding"
  business_tax_report: str = "businesstaxreport"

  @property
  def _company_support_ticket_received_email(self) -> str:
    return f"{self.company_support_ticket_received_email}_{self.template_region}"

  @property
  def _employee_preset_welcome_kit(self) -> str:
    return f"{self.employee_preset_welcome_kit}{self.template_region}"

  @property
  def _employee_flexible_welcome_kit(self) -> str:
    return f"{self.employee_flexible_welcome_kit}{self.template_region}"

  @property
  def _employee_one_time_welcome_kit(self) -> str:
    return f"{self.employee_one_time_welcome_kit}{self.template_region}"

  @property
  def _employee_update_benefit_preset_details_name(self) -> str:
    return f"{self.employee_update_benefit_preset_details_name}{self.template_region}"

  @property
  def _employee_update_benefit_flexible_details_name(self) -> str:
    return f"{self.employee_update_benefit_flexible_details_name}{self.template_region}"

  @property
  def _employee_recognition(self) -> str:
    return f"{self.employee_recognition}{self.template_region}"

  @property
  def _shareholder_verification(self) -> str:
    return f"{self.shareholder_verification}{self.template_region}"

  @property
  def _relationship_person_onboarding(self) -> str:
    return f"{self.relationship_person_onboarding}{self.template_region}"

  @property
  def _employee_reimbursement(self) -> str:
    return f"{self.employee_reimbursement}{self.template_region}"

  @property
  def _admin_welcome_kit(self) -> str:
    return f"{self.admin_welcome_kit}{self.template_region}"

  @property
  def _business_admin_created_name(self) -> str:
    return f"{self.business_admin_created_name}{self.template_region}"

  @property
  def _enrollment_draft(self) -> str:
    return f"{self.enrollment_draft}{self.template_region}"

  @property
  def _enrollment_invoice(self) -> str:
    return f"{self.enrollment_invoice}{self.template_region}"

  @property
  def _payment_reminder(self) -> str:
    return f"{self.payment_reminder}{self.template_region}"

  @property
  def _invoice_due(self) -> str:
    return f"{self.invoice_due}{self.template_region}"

  @property
  def _benefit_reminder(self) -> str:
    return f"{self.benefit_reminder}{self.template_region}"

  @property
  def _company_enrollment_review_name(self) -> str:
    return f"{self.company_enrollment_review_name}{self.template_region}"

  @property
  def _employee_reminder_benefit_use_name(self) -> str:
    return f"{self.employee_reminder_benefit_use_name}{self.template_region}"

  @property
  def _employee_one_payment_received(self) -> str:
    return f"{self.employee_one_payment_received}{self.template_region}"

  @property
  def _business_benefit_payday_name(self) -> str:
    return f"{self.business_benefit_payday_name}{self.template_region}"

  @property
  def _company_reminder_enroll_name(self) -> str:
    return f"{self.company_reminder_enroll_name}{self.template_region}"

  @property
  def _company_reminder_employees_name(self) -> str:
    return f"{self.company_reminder_employees_name}{self.template_region}"

  @property
  def _business_created_name(self) -> str:
    return f"{self.business_created}{self.template_region}"

  @property
  def _business_tax_report_name(self) -> str:
    return f"{self.business_tax_report}{self.template_region}"


class ApiConfig(BaseModel):
  config: Settings = Field(default_factory=lambda: get_settings(__file__))
  frankcompany: frankcompanySettings = Field(default_factory=frankcompanySettings)

  @property
  def template(self) -> EmailTemplateSettings:
    region = "UK" if self.config.region == "GB" else "US"
    return EmailTemplateSettings(template_region=region)


@lru_cache(maxsize=None)
def get_api_config() -> ApiConfig:
  return ApiConfig()


api_config: ApiConfig = get_api_config()
