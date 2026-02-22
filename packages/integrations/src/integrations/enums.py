"""
Enum definitions for integration types.
"""

from enum import Enum


class IntegrationTypeEnum(Enum):
  # Internal Integrations
  COMMUNICATION = "communication"
  # External Integrations
  MAILGUN = "mailgun"
