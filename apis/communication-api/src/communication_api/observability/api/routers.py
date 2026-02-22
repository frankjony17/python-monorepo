from common_api.responses import responses
from fastapi import APIRouter

from communication_api.observability.api.v1 import teams

api_router = APIRouter(responses=responses)

api_router.include_router(teams.router, prefix="/send-email")
