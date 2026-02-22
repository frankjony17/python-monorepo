from common_schemas.base_enum import BaseEnum


class HeartbeatStatus(BaseEnum):
  """Enumeration of possible heartbeat statuses."""

  OK = "OK"
  DEGRADED = "DEGRADED"
  ERROR = "ERROR"


class AlertSeverity(BaseEnum):
  """Enumeration of possible alert severity levels."""

  CRITICAL = "Critical"
  HIGH = "High"
  MEDIUM = "Medium"
  LOW = "Low"
  INFO = "Info"
