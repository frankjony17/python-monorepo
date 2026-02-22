from fastapi import APIRouter

from documents_api.config import api_config
from documents_api.transaction_usage_evidence.api.v1 import create as create_v1
from documents_api.transaction_usage_evidence.api.v1 import list as list_v1

api_router = APIRouter()

api_router.include_router(
  list_v1.router,
  prefix=api_config.config.api_v1_str + "/transaction-usage-evidence",
  tags=["Transaction Usage Evidence"],
)
api_router.include_router(
  create_v1.router,
  prefix=api_config.config.api_v1_str + "/transaction-usage-evidence",
  tags=["Transaction Usage Evidence"],
)
