import json
from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field, field_validator

from common_schemas.enums.observability import AlertSeverity


class AlertObservability(BaseModel):
  service_name: str = Field(
    ...,
    description="Name of the service that generated the alert",
    examples=["account-api-core"],
  )
  timestamp: datetime = Field(
    default=datetime.now(UTC), description="Timestamp of the alert in UTC", examples=["2024-10-19T22:00:00-04:00"]
  )
  severity: AlertSeverity = Field(
    ...,
    description="Severity level of the alert",
    examples=[AlertSeverity.CRITICAL],
  )
  message: str = Field(
    ...,
    description="Alert message detailing the issue",
    examples=["Database connection failed"],
  )
  details: str | dict[str, Any] = Field(
    default_factory=dict,
    description="Additional details about the alert",
    examples=[{"error_code": "DB_CONN_TIMEOUT", "retry_attempts": 3}],
  )

  @field_validator("timestamp", mode="after")
  def ensure_timestamp_in_utc(cls, v: datetime) -> datetime:
    """
    Ensure the timestamp is timezone-aware.
    """
    if v.tzinfo is None:
      v = v.replace(tzinfo=UTC)
    else:
      # Convert to UTC
      v = v.astimezone(UTC)
    return v

  @field_validator("details", mode="before")
  def ensure_details_in_python(cls, v: str | dict[str, Any]) -> dict[str, Any]:
    """
    Ensure the details are in Python dictionary format.
    """
    if isinstance(v, str):
      try:
        return json.loads(v)
      except json.JSONDecodeError as e:
        raise ValueError("Invalid JSON in 'details' field") from e
    return v
