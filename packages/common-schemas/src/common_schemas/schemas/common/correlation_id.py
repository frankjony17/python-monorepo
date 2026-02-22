import uuid
from uuid import UUID

from pydantic import BaseModel, Field


class CorrelationId(BaseModel):
  correlation_id: UUID = Field(
    ...,
    description="Unique identifier for the request. Used for correlation between requests.",
    examples=[uuid.uuid4()],
  )
