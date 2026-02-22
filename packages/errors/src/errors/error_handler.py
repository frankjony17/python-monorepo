"""Centralised exception handlers for FastAPI + OpenTelemetry."""

from __future__ import annotations

from typing import Any, Awaitable, Callable, Type

from fastapi import FastAPI, Request, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError, ResponseValidationError
from fastapi.responses import ORJSONResponse
from fastapi.utils import is_body_allowed_for_status_code
from loguru import logger
from opentelemetry import trace
from opentelemetry.trace import StatusCode
from pydantic import ValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from errors.http_errors import HTTPUnprocessableEntityError
from errors.schemas.error import Error
from errors.schemas.validation_problem_details import ValidationProblemDetails
from errors.utils import format_validation_errors


def tracer_record_and_log(exc: Exception, msg: str) -> None:
  """Annotate current span + log at DEBUG level."""
  span = trace.get_current_span()
  span.record_exception(exc)
  span.set_status(StatusCode.ERROR, msg)
  logger.debug(msg)

  if hasattr(exc, "detail"):
    logger.debug(getattr(exc, "detail"))


def json_response(status_code: int, detail: Any, headers: dict[str, str] | None = None) -> ORJSONResponse | Response:
  """Build a JSON/empty response, respecting RFC 7231 for certain codes."""

  if not is_body_allowed_for_status_code(status_code):
    return Response(status_code=status_code, headers=headers)

  return ORJSONResponse(status_code=status_code, content={"detail": jsonable_encoder(detail)}, headers=headers)


def handler(
  exc_cls: Type[Exception],
  status_code: int,
  detail_builder: Callable[[Exception], Any] | None = None,
) -> Callable[[Request, Exception], Awaitable[ORJSONResponse | Response]]:
  """Factory that returns a FastAPI exception handler."""

  async def inner(request: Request, exc: Exception):
    if not isinstance(exc, exc_cls):
      # fall through to the generic handler
      return await exception_handler(request, exc)

    tracer_record_and_log(exc, exc_cls.__name__)

    # Extract detail using builder or default
    detail = detail_builder(exc) if detail_builder else getattr(exc, "detail", str(exc))

    # Determine final status code (priority: detail.status > exc.status_code > default)
    final_status = getattr(detail, "status", getattr(exc, "status_code", status_code))

    return json_response(final_status, detail, getattr(exc, "headers", None))

  return inner


http_exception_handler = handler(
  StarletteHTTPException,
  detail_builder=lambda e: e.detail,  # type: ignore
  status_code=status.HTTP_400_BAD_REQUEST,  # Starlette already carries its own; we’ll override below
)

request_validation_exception_handler = handler(
  RequestValidationError,
  status.HTTP_422_UNPROCESSABLE_ENTITY,
  detail_builder=lambda exc: ValidationProblemDetails(
    title="Validation Error",
    status=status.HTTP_422_UNPROCESSABLE_ENTITY,
    detail="Invalid request payload",
    validation_errors=format_validation_errors(exc.errors()),  # type: ignore
  ),
)

http_unprocessable_entity_exception_handler = handler(
  HTTPUnprocessableEntityError,
  status.HTTP_422_UNPROCESSABLE_ENTITY,
  detail_builder=lambda exc: ValidationProblemDetails(
    title="Validation Error",
    status=status.HTTP_422_UNPROCESSABLE_ENTITY,
    detail=exc.detail,
    validation_errors=[Error(parameter=exc.extra_args.get("parameters"), message=exc.detail, type=None)],
  ),
)

validation_exception_handler = handler(
  ValidationError,
  status.HTTP_422_UNPROCESSABLE_ENTITY,
  detail_builder=lambda exc: ValidationProblemDetails(
    title="Validation Error",
    status=status.HTTP_422_UNPROCESSABLE_ENTITY,
    detail="Validation failed",
    validation_errors=format_validation_errors(exc.errors()),  # type: ignore
  ),
)


async def exception_handler(_: Request, exc: Exception) -> ORJSONResponse:
  """Generic exception handler."""
  tracer_record_and_log(exc, "Internal server error")

  return ORJSONResponse(
    {"detail": "An unexpected error occurred.", "error": str(exc)},
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
  )


def setup_exception_handlers(app: FastAPI) -> None:
  """Register all exception handlers on *app*."""
  app.add_exception_handler(StarletteHTTPException, http_exception_handler)
  app.add_exception_handler(RequestValidationError, request_validation_exception_handler)
  app.add_exception_handler(ResponseValidationError, request_validation_exception_handler)
  app.add_exception_handler(HTTPUnprocessableEntityError, http_unprocessable_entity_exception_handler)
  app.add_exception_handler(ValidationError, validation_exception_handler)
  app.add_exception_handler(Exception, exception_handler)
