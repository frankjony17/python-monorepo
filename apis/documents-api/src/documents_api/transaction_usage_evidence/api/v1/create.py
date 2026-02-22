from common_api.responses import responses
from common_schemas.schemas.documents.v1.usage_proof_request.create import CreateUsageProofRequest
from common_schemas.schemas.documents.v1.usage_proof_request.list import GetUsageProofRequest
from fastapi import APIRouter, status

from documents_api.dependencies import TransactionUsageEvidenceServiceDependency

router = APIRouter(responses=responses)


@router.post(
  "/",
  summary="Create a new usage proof request",
  response_model=GetUsageProofRequest,
  status_code=status.HTTP_201_CREATED,
)
async def create_usage_proof_request(
  usage_proof_request_service: TransactionUsageEvidenceServiceDependency,
  usage_proof_request_schema: CreateUsageProofRequest,
) -> GetUsageProofRequest:
  return await usage_proof_request_service.create(usage_proof_request_schema)
