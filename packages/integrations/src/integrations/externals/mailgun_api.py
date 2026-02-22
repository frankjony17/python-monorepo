"""
Client integration for interacting with the mailgun service.
"""

import json
from dataclasses import dataclass

from pydantic import EmailStr

from integrations.config import integrations_settings
from integrations.integration_base import BaseIntegration


@dataclass
class MailgunAPI(BaseIntegration):
  async def send_email(
    self,
    recipients: list[EmailStr],
    from_email: EmailStr | None = None,
    template_name: str | None = None,
    subject: str | None = None,
    cc: list[EmailStr] | None = None,
    bcc: list[EmailStr] | None = None,
    attachments: list[tuple[str, tuple[str, bytes, str]]] | None = None,
    template_params: dict[str, str] | None = None,
    html_content: str | None = None,
  ):
    """A generalized method to send an email using the Mailgun API."""

    # Convert lists of email addresses to comma-separated strings
    recipients_str = self._comma_separated_string(recipients)
    cc_email_str = self._comma_separated_string(cc) if cc else None
    bcc_email_str = self._comma_separated_string(bcc) if bcc else None

    optional_fields: dict[str, str] = {}
    # Add cc and bcc to the payload if provided
    if cc_email_str:
      optional_fields["cc"] = cc_email_str

    if bcc_email_str:
      optional_fields["bcc"] = bcc_email_str

    _from_email = from_email or integrations_settings.mailgun_api.email_from

    if not template_params:
      template_params = {}

    # Prepare the payload
    data_payload = {
      "from": _from_email,
      "to": recipients_str,
      "h:sender": _from_email,
      "subject": subject,
      "t:variables": json.dumps(template_params),
      "h:X-Mailgun-Variables": json.dumps(template_params),
      **optional_fields,
    }

    # Add template or html content, but not both
    if template_name:
      data_payload["template"] = template_name
    elif html_content:
      data_payload["html"] = html_content
    else:
      # If neither template nor html is provided, add a default text
      data_payload["text"] = "Email content"

    await self.http.post(
      path="messages", auth=("api", integrations_settings.mailgun_api.api_key), data=data_payload, files=attachments
    )

  def _comma_separated_string(self, email_list: list[EmailStr]) -> str:
    return ",".join(email_list)
