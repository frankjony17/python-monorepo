from fastapi import APIRouter

from common_api.api.v1 import root as root_v1

api_router = APIRouter()
api_router.include_router(root_v1.router, tags=["Common"])
