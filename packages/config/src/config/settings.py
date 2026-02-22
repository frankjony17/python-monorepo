"""
Application settings configuration.

This module provides the main settings class that aggregates all configuration
components and supports API-specific environment files.
"""

from pathlib import Path

from pydantic import Field

from config.base import WORKSPACE_ROOT, CommonSettings, project_dir
from config.utils import project_info_for


class Settings(CommonSettings):
  root_path: Path = WORKSPACE_ROOT
  name: str = Field(default="unknown")
  version: str = Field(default="0.0.0")
  description: str = Field(default="")
  contact: dict[str, str] = Field(default_factory=dict)
  api_v1_str: str = Field(default="/api/v1", validation_alias="API_V1_STR")


def get_settings(config_path: str | None = None) -> Settings:
  _dir = project_dir(config_path)
  project_info = project_info_for(_dir)

  return Settings(
    root_path=WORKSPACE_ROOT,
    name=project_info.get("name", "unknown"),
    version=project_info.get("version", "0.0.0"),
    description=project_info.get("description", ""),
    contact=project_info.get("contact") or {},
  )


gs = get_settings()
