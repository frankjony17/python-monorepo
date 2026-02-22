from __future__ import annotations

from config.base import EnvBaseSettings
from config.utils import set_default_host
from pydantic import BaseModel, Field, HttpUrl, ValidationInfo, field_validator


class BaseIntegrationSettings(EnvBaseSettings):
  host: str
  port: int
  url: HttpUrl = Field(default_factory=lambda: HttpUrl("http://localhost:8000"), validate_default=True)

  @field_validator("host")
  @classmethod
  def _set_default_host(cls, v: str, info: ValidationInfo) -> str:
    is_running_in_docker = info.data.get("is_running_in_docker", False)
    return set_default_host(v, is_running_in_docker)

  @field_validator("url", mode="before")
  def assemble_url(cls, _: str | None, info: ValidationInfo) -> HttpUrl:
    host = info.data.get("host")
    port = info.data.get("port")
    return HttpUrl(f"http://{host}:{port}")


class CommunicationCoreSettings(BaseIntegrationSettings):
  host: str = Field(default="localhost", validation_alias="COMMUNICATION_HOST", validate_default=True)
  port: int = Field(default=8008, validation_alias="COMMUNICATION_PORT")


class MailgunCoreSettings(EnvBaseSettings):
  domain: str = Field(default="mg.frankcompany.com", validation_alias="MAILGUN_DOMAIN")
  email_from: str = Field("frankcompany <hello@gmail.com>", validation_alias="MAILGUN_FROM")
  api_key: str | None = Field(default=None, validation_alias="MAILGUN_API_KEY")
  max_recipients: int = Field(50, validation_alias="MAILGUN_MAX_RECIPIENTS")

  @property
  def url(self) -> HttpUrl:
    return HttpUrl(f"https://api.eu.mailgun.net/v3/{self.domain}/")


class IntegrationsSettings(BaseModel):
  # Core integrations
  communication_core: CommunicationCoreSettings = CommunicationCoreSettings()
  # External integrations
  mailgun_api: MailgunCoreSettings = MailgunCoreSettings()


def get_integrations_settings() -> IntegrationsSettings:
  return IntegrationsSettings()


integrations_settings = get_integrations_settings()
