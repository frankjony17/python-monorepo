from common_schemas.enums.health_status import HealthCheckStatus
from common_schemas.schemas.common.health_check import HealthCheck
from errors.schemas.problem_details import ProblemDetails
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from database.database import perform_db_healthcheck


async def db_healthcheck(async_session: AsyncSession) -> HealthCheck:
  is_db_healthy = await perform_db_healthcheck(async_session)

  if is_db_healthy:
    return HealthCheck(status=HealthCheckStatus.PASS, output="Service is healthy")

  raise HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail=ProblemDetails(
      title="DB health check failed",
      detail="DB health check failed",
      status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    ).model_dump(exclude_unset=True),
  )
