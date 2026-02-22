"""Health check status enumeration."""

from enum import auto

from common_schemas.base_enum import BaseEnum


class HealthCheckStatus(BaseEnum):
  """Health check status values."""

  PASS = auto()
  FAIL = auto()
  WARN = auto()
