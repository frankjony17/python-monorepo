"""
Factory for creating integrations.
"""

from typing import Any

from config.settings import gs
from http_client import HTTPClientAdapter
from loguru import logger

from integrations.apis.communication_api import (
  CommunicationAPI,
)
from integrations.config import integrations_settings
from integrations.enums import IntegrationTypeEnum
from integrations.externals.mailgun_api import MailgunAPI


class IntegrationFactory:
  """
  Factory for creating integrations.

  This factory provides methods for creating integrations with the new HTTPClientAdapter.
  """

  _integrations: dict[str, dict[str, Any]] = {
    # Core integrations
    "communication": {"api_class": CommunicationAPI, "base_url": integrations_settings.communication_core.url},
    # External integrations
    "mailgun": {"api_class": MailgunAPI, "base_url": integrations_settings.mailgun_api.url},
  }

  @classmethod
  def create(
    cls,
    type: IntegrationTypeEnum,
  ) -> CommunicationAPI | MailgunAPI:
    """
    Create an integration of the specified type.

    Args:
        type: Type of integration to create

    Returns:
        The created integration of the appropriate type

    Raises:
        ValueError: If the integration type is not supported
    """
    if type.value not in cls._integrations:
      supported_types = ", ".join(cls._integrations.keys())
      raise ValueError(f"Unsupported integration type: {type}. Supported types: {supported_types}")

    integration = cls._integrations[type.value]

    http_client = HTTPClientAdapter(base_url=str(integration["base_url"]), task=gs.name)

    logger.info(
      f"Creating {type} integration with base URL {integration['base_url']}",
      integration_type=type,
      base_url=integration["base_url"],
    )

    return integration["api_class"](http=http_client)
