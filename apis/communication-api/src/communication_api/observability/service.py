from dataclasses import dataclass, field

from common_schemas.schemas.communication.v1.email_request import EmailRequest
from integrations import IntegrationTypeEnum as T
from integrations.externals.mailgun_api import MailgunAPI
from integrations.integration_factory import IntegrationFactory as Factory

from communication_api.config import api_config


@dataclass
class ObservabilityEmailService:
  mailgun_api: MailgunAPI = field(default_factory=lambda: Factory.create(T.MAILGUN))

  async def send_heartbeat_email(self, email_params: EmailRequest) -> None:
    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=email_params.subject,
      html_content=email_params.html_content,
      cc=email_params.cc,
      bcc=email_params.bcc,
      attachments=email_params.attachments,
    )

  async def send_alert_email(self, email_params: EmailRequest):
    await self.mailgun_api.send_email(
      from_email=f"frankcompany Benefits <{api_config.frankcompany.correspondence_email}>",
      recipients=email_params.recipients,
      subject=email_params.subject,
      html_content=email_params.html_content,
      cc=email_params.cc,
      bcc=email_params.bcc,
      attachments=email_params.attachments,
    )
