from datetime import UTC, datetime

from pydantic import BaseModel, Field


class RateLimitHeaders(BaseModel):
  rate_limit_limit: int = Field(ge=1, le=2147483647, description="Request limit per minute.", examples=[200])
  rate_limit_remaining: int = Field(
    ge=1, le=2147483647, description="The number of requests left for the time window.", examples=[20]
  )
  rate_limit_reset: datetime = Field(
    ...,
    description="The UTC date/time at which the current rate limit window resets.",
    examples=[datetime.now(tz=UTC)],
  )
