from uuid import UUID

from common_api.base_service import BaseService
from common_schemas.enums.documents.usage_proof_status import UsageProofStatus
from common_schemas.schemas.documents.v1.usage_proof_request.create import CreateUsageProofRequest
from common_schemas.schemas.documents.v1.usage_proof_request.list import GetUsageProofRequest
from sqlalchemy.ext.asyncio import AsyncSession

from documents_api.transaction_usage_evidence.models import TransactionUsageEvidenceModel
from documents_api.transaction_usage_evidence.repository import TransactionUsageEvidenceRepository


class TransactionUsageEvidenceService(BaseService):
  def __init__(self, async_session: AsyncSession):
    self.repository = TransactionUsageEvidenceRepository(async_session)

  async def create(self, schema: CreateUsageProofRequest) -> GetUsageProofRequest:
    # Use mode='json' to serialize enums to their string values
    data = schema.model_dump(mode="json")
    model = TransactionUsageEvidenceModel(**data)
    created = await self.repository.create(model)

    return GetUsageProofRequest(**created.model_dump())

  async def list(
    self,
    status: UsageProofStatus | None = None,
    client_ids: list[UUID] | None = None,
    tax_benefit_ids: list[UUID] | None = None,
    benefit_ids: list[UUID] | None = None,
    transaction_ids: list[UUID] | None = None,
    account_ids: list[UUID] | None = None,
    limit: int = 20,
    skip: int = 0,
  ) -> list[GetUsageProofRequest]:
    models = await self.repository.list(
      status=status,
      client_ids=client_ids,
      tax_benefit_ids=tax_benefit_ids,
      benefit_ids=benefit_ids,
      transaction_ids=transaction_ids,
      account_ids=account_ids,
      limit=limit,
      skip=skip,
    )

    return [GetUsageProofRequest(**item.model_dump()) for item in models]
