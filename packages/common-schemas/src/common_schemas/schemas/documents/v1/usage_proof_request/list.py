from datetime import datetime
from uuid import UUID

from pydantic import Field

from common_schemas.schemas.documents.v1.usage_proof_request.create import CreateUsageProofRequest


class GetUsageProofRequest(CreateUsageProofRequest):
  id: UUID = Field(..., description="Unique identifier")
  created_at: datetime = Field(..., description="Creation timestamp")
  updated_at: datetime = Field(..., description="Last update timestamp")
  deleted_at: datetime | None = Field(None, description="Soft delete timestamp")
