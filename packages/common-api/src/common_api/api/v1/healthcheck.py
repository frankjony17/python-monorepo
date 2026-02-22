from common_schemas.enums.health_status import HealthCheckStatus
from common_schemas.schemas.common.health_check import HealthCheck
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
async def get_healthcheck() -> HealthCheck:
  """
  Health status of this API. If It is healthy with degradation, for example
  without a working cache, but properly delivering responses, it should return
  status 200 with response body field `status` of `warn`.
  This is so that simple balancers and gateways keep the service in operation,
  while more advanced ones may reduce the load on the faulty one.
  """
  return HealthCheck(status=HealthCheckStatus.PASS, output="Service is healthy")
