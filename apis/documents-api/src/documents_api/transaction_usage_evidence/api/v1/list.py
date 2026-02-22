from uuid import UUID

from common_api.responses import responses
from common_schemas.enums.documents.usage_proof_status import UsageProofStatus
from common_schemas.schemas.documents.v1.usage_proof_request.list import GetUsageProofRequest
from fastapi import APIRouter, Query, status

from documents_api.dependencies import TransactionUsageEvidenceServiceDependency

router = APIRouter(responses=responses)


@router.get(
  "/",
  summary="List all usage proof requests with optional filters",
  response_model=list[GetUsageProofRequest],
  status_code=status.HTTP_200_OK,
)
async def list_usage_proof_requests(
  usage_proof_request_service: TransactionUsageEvidenceServiceDependency,
  request_status: UsageProofStatus | None = Query(
    None,
    alias="status",
    description="Filter by proof request status",
  ),
  client_ids: list[UUID] | None = Query(None, description="Filter by client IDs"),
  tax_benefit_ids: list[UUID] | None = Query(None, description="Filter by tax benefit IDs"),
  benefit_ids: list[UUID] | None = Query(None, description="Filter by benefit IDs"),
  transaction_ids: list[UUID] | None = Query(None, description="Filter by transaction IDs"),
  account_ids: list[UUID] | None = Query(None, description="Filter by account IDs"),
  limit: int = Query(20, ge=1, le=100, description="Maximum number of results to return"),
  skip: int = Query(0, ge=0, description="Number of results to skip"),
) -> list[GetUsageProofRequest]:
  return await usage_proof_request_service.list(
    status=request_status,
    client_ids=client_ids,
    tax_benefit_ids=tax_benefit_ids,
    benefit_ids=benefit_ids,
    transaction_ids=transaction_ids,
    account_ids=account_ids,
    limit=limit,
    skip=skip,
  )
