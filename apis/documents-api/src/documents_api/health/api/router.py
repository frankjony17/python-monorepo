from fastapi import APIRouter

from documents_api.health.api.v1 import healthcheck as healthcheck_v1

api_router = APIRouter()
api_router.include_router(healthcheck_v1.router, prefix="/healthcheck", tags=["Common"])
