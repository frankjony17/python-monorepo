from common_schemas.schemas.common.health_check import HealthCheck
from database.dependencies import AsyncSessionDependency
from database.health import db_healthcheck
from errors.schemas.problem_details import ProblemDetails
from fastapi import APIRouter

router = APIRouter()


@router.get(
  "",
  responses={
    200: {
      "model": HealthCheck,
      "description": "States that this API is healthy, even if with converns.",
    },
    401: {"model": ProblemDetails, "description": "Unauthorized"},
    403: {"model": ProblemDetails, "description": "Forbidden"},
    500: {"model": ProblemDetails, "description": "Internal error"},
  },
  tags=["Common"],
  summary="Health status of this API",
  response_model_by_alias=True,
)
async def get_healthcheck(async_session: AsyncSessionDependency) -> HealthCheck:
  return await db_healthcheck(async_session)
