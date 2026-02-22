"""
Email request schema v1.

This module contains the v1 email request schema.
"""

from typing import Any

from pydantic import Field

from common_schemas.base_schema import BaseSchema


class EmailRequestV1(BaseSchema):
  """Email request schema for v1 API."""

  recipients: list[str] = Field(..., description="List of email recipients")
  subject: str | None = Field(None, description="Email subject")
  html_content: str | None = Field(None, description="HTML content of the email")
  cc: list[str] | None = Field(None, description="List of CC recipients")
  bcc: list[str] | None = Field(None, description="List of BCC recipients")
  attachments: list[Any] | None = Field(None, description="List of email attachments")
  template_name: str | None = Field(None, description="Template name for templated emails")
  template_params: dict[str, Any] | None = Field(None, description="Template parameters")


# Alias for backward compatibility
EmailRequest = EmailRequestV1
