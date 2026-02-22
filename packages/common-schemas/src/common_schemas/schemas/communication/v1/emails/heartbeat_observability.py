from datetime import UTC, datetime

from pydantic import BaseModel, Field, field_validator

from common_schemas.enums.observability import HeartbeatStatus


class HeartbeatObservability(BaseModel):
  service_name: str = Field(
    ...,
    description="Name of the service sending the heartbeat",
    examples=["account-api-core"],
  )

  timestamp: datetime = Field(
    default_factory=lambda: datetime.now(UTC),
    description="Timestamp of the heartbeat in UTC",
    examples=["2024-10-19T22:00:00-04:00"],
  )
  status: HeartbeatStatus = Field(
    default=HeartbeatStatus.OK,
    description="Status of the service",
    examples=[HeartbeatStatus.OK],
  )

  @field_validator("timestamp", mode="after")
  def ensure_timestamp_in_utc(cls, v: datetime) -> datetime:
    """
    Ensure the timestamp is timezone-aware.
    """
    if v.tzinfo is None:
      return v.replace(tzinfo=UTC)
    # Convert to UTC
    return v.astimezone(UTC)
