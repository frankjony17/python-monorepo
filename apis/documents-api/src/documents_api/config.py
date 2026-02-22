from functools import lru_cache

from config.base import EnvBaseSettings
from config.settings import Settings, get_settings
from database.config import PostgresDatabaseSettings, db_settings
from pydantic import Field, model_validator


class ApiConfig(EnvBaseSettings):
  config: Settings = Field(default_factory=lambda: get_settings(__file__))
  postgres: PostgresDatabaseSettings = db_settings.postgres
  db_schema: str | None = Field(default=None, validation_alias="DOCUMENT_DB_SCHEMA")

  @model_validator(mode="after")
  def override_schema(self):
    """Override the schema name in postgres settings if db_schema is provided."""
    if self.db_schema:
      postgres_dict = db_settings.postgres.model_dump()
      postgres_dict["db_schema"] = self.db_schema
      # Use model_construct to bypass environment variable reading
      self.postgres = PostgresDatabaseSettings.model_construct(**postgres_dict)
    return self


@lru_cache(maxsize=None)
def get_api_config() -> ApiConfig:
  return ApiConfig()


api_config: ApiConfig = get_api_config()
