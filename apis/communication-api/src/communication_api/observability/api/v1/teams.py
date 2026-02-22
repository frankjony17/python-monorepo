from datetime import UTC, datetime

from common_api.utils import get_attachments_not_required
from common_schemas.enums.observability import AlertSeverity, HeartbeatStatus
from common_schemas.schemas.common.responses import SuccessResponse
from common_schemas.schemas.communication.v1.email_request import EmailRequest
from common_schemas.schemas.communication.v1.emails.alert_observability import AlertObservability
from common_schemas.schemas.communication.v1.emails.heartbeat_observability import HeartbeatObservability
from fastapi import APIRouter, Depends, Form, UploadFile

from communication_api.dependencies import ObservabilityEmailServiceDependency
from communication_api.observability.utils import generate_alert_html, generate_heartbeat_html

router = APIRouter()


@router.post("/heartbeat")
async def send_heartbeat(
  service: ObservabilityEmailServiceDependency,
  # Parameters
  service_name: str = Form(..., description="Name of the service sending the heartbeat", examples=["account-api-core"]),
  timestamp: datetime = Form(
    default_factory=lambda: datetime.now(UTC),
    examples=[datetime.now(UTC)],
    description="Timestamp of the heartbeat in UTC",
  ),
  status: HeartbeatStatus = Form(
    default=HeartbeatStatus.OK, description="Status of the service", examples=[HeartbeatStatus.OK]
  ),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = HeartbeatObservability(
    service_name=service_name,
    timestamp=timestamp,
    status=status,
  )
  email_params = EmailRequest(
    recipients=["Heartbeats - Observability <56349fe5.frankcompany.com@uk.teams.ms>"],
    subject=subject or f"Heartbeat from {email_data.service_name}",
    html_content=generate_heartbeat_html(email_data),
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_heartbeat_email(email_params=email_params)
  return SuccessResponse(message="Email sent successfully")


@router.post("/alert")
async def send_alert(
  service: ObservabilityEmailServiceDependency,
  # Parameters
  service_name: str = Form(
    ..., description="Name of the service that generated the alert", examples=["account-api-core"]
  ),
  timestamp: datetime = Form(
    default_factory=lambda: datetime.now(UTC), examples=[datetime.now(UTC)], description="Timestamp of the alert in UTC"
  ),
  severity: AlertSeverity = Form(..., description="Severity level of the alert", examples=[AlertSeverity.CRITICAL]),
  message: str = Form(..., description="Alert message detailing the issue", examples=["Database connection failed"]),
  details: str = Form(
    ...,
    description="Additional details about the alert as JSON string",
    examples=['{"error_code": "DB_CONN_TIMEOUT", "retry_attempts": 3}'],
  ),
  # Optional Parameters
  subject: str | None = Form(None, description="Email subject"),
  cc: list[str] | None = Form(default=None, description="List of CC email addresses"),
  attachments: list[UploadFile] | None = Depends(get_attachments_not_required),
):
  email_data = AlertObservability(
    service_name=service_name,
    timestamp=timestamp,
    severity=severity,
    message=message,
    details=details,
  )
  email_params = EmailRequest(
    recipients=["Alerts - Observability <a90f47d2.frankcompany.com@uk.teams.ms>"],
    subject=subject or f"Alert: {email_data.severity} from {email_data.service_name}",
    html_content=generate_alert_html(email_data),
    cc=cc or [],
    attachments=attachments,
  )

  await service.send_alert_email(email_params=email_params)
  return SuccessResponse(message="Email sent successfully")
