import multiprocessing
from pathlib import Path

from config.base import EnvBaseSettings
from config.settings import WORKSPACE_ROOT
from config.utils import set_default_host
from pydantic import BaseModel, Field, ValidationInfo, field_validator


class PostgresDatabaseSettings(EnvBaseSettings):
  host: str = Field(default="localhost", validation_alias="POSTGRES_SERVER")
  port: int = Field(default=9000, validation_alias="POSTGRES_PORT")
  user: str = Field(default="postgres", validation_alias="POSTGRES_USER")
  password: str = Field(default="postgres", validation_alias="POSTGRES_PASSWORD")

  # This setting stores the name of your Postgres database.
  db: str = Field(default="app", validation_alias="POSTGRES_DB")
  db_schema: str = Field(default="core", validation_alias="POSTGRES_SCHEMA")
  max_pool_size: int = Field(
    default_factory=lambda: 1000 // multiprocessing.cpu_count(), validation_alias="POSTGREES_MAX_POOL_SIZE"
  )
  exclude_tables: list[str] = Field(default_factory=list, validation_alias="DB_EXCLUDE_TABLES")
  url: str = Field(default_factory=lambda: "placeholder", validation_alias="POSTGRES_URL")

  @field_validator("host")
  @classmethod
  def _set_default_host(cls, host: str, info: ValidationInfo) -> str:
    is_in_docker = info.data.get("is_running_in_docker", False)
    return set_default_host(host, is_in_docker)

  @field_validator("url", mode="before")
  @classmethod
  def assemble_postgres_url(cls, _value: str | None, info: ValidationInfo) -> str:
    schema = "postgresql+asyncpg"
    user = info.data["user"]
    password = info.data["password"]
    host = info.data["host"]
    port = info.data["port"]
    db = info.data["db"]
    path = f"/{db or ''}"
    return f"{schema}://{user}:{password}@{host}:{port}{path}"


class DatabaseSettings(BaseModel):
  postgres: PostgresDatabaseSettings = PostgresDatabaseSettings()
  data_dir: Path = WORKSPACE_ROOT / "data"


def get_database_settings() -> DatabaseSettings:
  return DatabaseSettings()


db_settings = get_database_settings()
