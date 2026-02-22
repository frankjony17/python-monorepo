from typing import Annotated

from database.dependencies import AsyncSessionDependency
from fastapi import Depends

from documents_api.transaction_usage_evidence.service import TransactionUsageEvidenceService


def get_transaction_usage_evidence_service(
  async_session: AsyncSessionDependency,
) -> TransactionUsageEvidenceService:
  return TransactionUsageEvidenceService(async_session)


TransactionUsageEvidenceServiceDependency = Annotated[
  TransactionUsageEvidenceService, Depends(get_transaction_usage_evidence_service)
]
