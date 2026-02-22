from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from config.utils import find_root_pyproject, is_running_in_docker

# Find project root and get project information
# Workspace root (monorepo)
WORKSPACE_ROOT: Path = find_root_pyproject()
WORKSPACE_ENV = WORKSPACE_ROOT / ".env"
STATIC_DIR = WORKSPACE_ROOT / "static"


def project_dir(config_path: str | None = None) -> Path:
  if config_path is None:
    return WORKSPACE_ROOT
  project_dir = Path(config_path).resolve().parents[2]
  return project_dir


class EnvBaseSettings(BaseSettings):
  model_config = SettingsConfigDict(
    env_file_encoding="utf-8",
    env_nested_delimiter="__",
    case_sensitive=False,
    extra="ignore",
  )
  environment: Literal["local", "development", "staging", "demo", "production"] = Field(
    default="local", alias="ENVIRONMENT"
  )
  is_running_in_docker: bool = is_running_in_docker()


class CommonSettings(EnvBaseSettings):
  # Country specific settings
  billing_country_id: str = Field(default="833e033a-857e-4342-a1df-1db0dc45339a", validation_alias="BILLING_COUNTRY_ID")
  region: str = Field(default="GB", alias="REGION")
  currency_symbol: str = Field(default="£", alias="CURRENCY_SYMBOL")

  @model_validator(mode="after")
  def set_region_and_currency(self) -> CommonSettings:
    region_map = {
      "833e033a-857e-4342-a1df-1db0dc45339a": ("GB", "£"),
      "272f64bf-beaa-400f-8d41-dc357573ea12": ("US", "$"),
    }

    region_currency = region_map.get(self.billing_country_id)
    if not region_currency:
      raise ValueError(f"Unknown billing country ID: {self.billing_country_id}")

    self.region, self.currency_symbol = region_currency

    return self

  @property
  def default_currency(self) -> Literal["gbp", "usd"]:
    if self.region == "GB":
      return "gbp"
    return "usd"
