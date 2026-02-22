from uuid import UUID

from pydantic import Field

from common_schemas.base_schema import BaseSchema
from common_schemas.enums.documents.usage_proof_status import UsageProofStatus


class CreateUsageProofRequest(BaseSchema):
  transaction_id: UUID = Field(..., description="Reference to the transaction that requires proof")
  account_id: UUID = Field(..., description="Reference to the account of the client/customer")
  client_id: UUID = Field(..., description="Reference to the client/customer")
  tax_benefit_id: UUID = Field(..., description="Reference to the tax fiscal benefit category")
  benefit_id: UUID = Field(..., description="Reference to the frankcompany benefit")
  status: UsageProofStatus = Field(default=UsageProofStatus.pending, description="Current status of the proof request")
