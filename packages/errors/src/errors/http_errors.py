import traceback
from typing import Any

from fastapi import HTTPException, status
from loguru import logger


class HTTPError(HTTPException):
  """Base HTTP exception class with logging capabilities."""

  def __init__(
    self,
    status_code: int,
    details: str,
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
    severity: int = 0,
  ) -> None:
    """
    Initialize a new HTTP error.

    Args:
        status_code: HTTP status code
        details: Error message
        extra_args: Additional context data
        stacktrace: Optional stack trace
        severity: Log severity level (20=INFO, 30=WARNING, 50=CRITICAL, 0=ERROR)
    """
    self.status_code = status_code
    self.detail = details
    self.extra_args = extra_args or {}

    if not stacktrace:
      stacktrace = traceback.format_exception(type(self), self, self.__traceback__)

    # Prepare log message
    log_message = (
      f"[FAIL] Error occurred:\n"
      f"  Status Code: {status_code}\n"
      f"  Details: {details}\n"
      f"  Stacktrace:\n    {''.join(stacktrace)}"
    )
    if self.extra_args:
      log_message += f"\n  Extra Args: {self.extra_args}"

    # Log with appropriate severity
    logger_context = logger.bind(
      status_code=status_code,
      severity=severity,
      stacktrace=stacktrace,
      extra_args=self.extra_args,
    )

    match severity:
      case 20:  # INFO
        logger_context.info(log_message)
      case 30:  # WARNING
        logger_context.warning(log_message)
      case 50:  # CRITICAL
        logger_context.critical(log_message)
      case _:  # ERROR
        logger_context.error(log_message)

    super().__init__(status_code, details)


class InternalServerError(HTTPError):
  """Exception raised for 500 Internal Server errors."""

  def __init__(
    self,
    details: str = "An unexpected error occurred on the server",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=50,  # CRITICAL
    )


class HTTPUnprocessableEntityError(HTTPError):
  """Exception raised for 422 Unprocessable Entity errors."""

  def __init__(
    self,
    details: str = "Invalid input data provided",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=30,  # WARNING
    )


class HTTPNotFoundError(HTTPError):
  """Exception raised for 404 Not Found errors."""

  def __init__(
    self,
    details: str = "The requested resource was not found",
    url: str | None = None,
    extra_args: dict[str, Any] | None = None,
  ) -> None:
    if url:
      details = f"{details} - [url={url}]"
    super().__init__(
      status_code=status.HTTP_404_NOT_FOUND,
      details=details,
      extra_args=extra_args,
      severity=30,  # WARNING
    )


class HTTPBadRequestError(HTTPError):
  """Exception raised for 400 Bad Request errors."""

  def __init__(
    self,
    details: str = "The request was invalid or cannot be served",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_400_BAD_REQUEST,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=30,  # WARNING
    )


class HTTPUnauthorizedError(HTTPError):
  """Exception raised for 401 Unauthorized errors."""

  def __init__(
    self,
    details: str = "Authentication is required to access this resource",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_401_UNAUTHORIZED,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=30,  # WARNING
    )


class HTTPForbiddenError(HTTPError):
  """Exception raised for 403 Forbidden errors."""

  def __init__(
    self,
    details: str = "You don't have permission to access this resource",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_403_FORBIDDEN,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=30,  # WARNING
    )


class HTTPConflictError(HTTPError):
  """Exception raised for 409 Conflict errors."""

  def __init__(
    self,
    details: str = "The request conflicts with the current state of the resource",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_409_CONFLICT,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=30,  # WARNING
    )


class HTTPConnectionError(HTTPError):
  """Exception raised for connection errors."""

  def __init__(
    self,
    details: str = "Failed to establish a connection to the server",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=40,  # ERROR
    )


class HTTPTimeoutError(HTTPError):
  """Exception raised for timeout errors."""

  def __init__(
    self,
    details: str = "The request timed out while waiting for a response",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_504_GATEWAY_TIMEOUT,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=40,  # ERROR
    )


class HttpMaxRetriesRequestException(HTTPError):
  """Exception raised for max retries request errors."""

  def __init__(
    self,
    details: str = "Max retries request errors",
    extra_args: dict[str, Any] | None = None,
    stacktrace: list[str] | None = None,
  ) -> None:
    super().__init__(
      status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      details=details,
      extra_args=extra_args,
      stacktrace=stacktrace,
      severity=50,
    )
