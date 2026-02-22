import uuid
from uuid import UUID

from pydantic import BaseModel, Field


class IdempotencyKey(BaseModel):
  idempotency_key: UUID = Field(
    ...,
    description="Idempotency Key used to guarantee the operation to be executed no more than once.",
    examples=[uuid.uuid4()],
  )
