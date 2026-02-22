from config.base import EnvBaseSettings
from pydantic import Field


class HttpSettings(EnvBaseSettings):
  basic_headers: dict[str, str] = {"Content-Type": "application/json"}
  timeout: float = Field(default=30, gt=0, validation_alias="HTTP_TIMEOUT")
  max_attempts: int = Field(default=3, gt=0, validation_alias="HTTP_MAX_ATTEMPTS")
  time_sleep: float = Field(default=0.3, gt=0, validation_alias="HTTP_TIME_SLEEP")


def get_http_settings() -> HttpSettings:
  return HttpSettings()


http_settings = get_http_settings()
