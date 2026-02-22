import traceback
from collections.abc import Awaitable, Callable
from functools import wraps
from typing import Any, TypeVar

from errors.http_errors import HTTPError, HTTPUnprocessableEntityError, InternalServerError
from errors.schemas.validation_problem_details import ValidationProblemDetails
from errors.utils import format_validation_errors, format_validation_errors_to_string
from fastapi import status
from loguru import logger
from pydantic import BaseModel, ValidationError

T = TypeVar("T")


class ExceptionsWrapperConfig(BaseModel):
  enabled: bool = True
  log_exceptions: bool = True


def exceptions_wrapper(_: ExceptionsWrapperConfig = ExceptionsWrapperConfig()):
  def decorator(func: Callable[..., Awaitable[T]]) -> Callable[..., Awaitable[T]]:
    @wraps(func)
    async def wrapped_func(*args: Any, **kwargs: Any) -> T:
      """
      The wrapper function that is returned by the decorator. It captures the exceptions
      thrown by `func` and raises more specific exceptions instead.

      Args:
          *args: Positional arguments to be passed to `func`.
          **kwargs: Keyword arguments to be passed to `func`.

      Returns:
          Any: The result of the `func` function if it completes successfully.
      """
      try:
        return await func(*args, **kwargs)
      except ValidationError as exc:
        formatted_errors = format_validation_errors(exc.errors())
        validation_details = ValidationProblemDetails(
          title="Validation Error",
          status=status.HTTP_500_INTERNAL_SERVER_ERROR,
          detail="Invalid query parameters combination",
          validation_errors=formatted_errors,
        )
        raise HTTPUnprocessableEntityError(details=str(validation_details)) from exc

    return wrapped_func

  return decorator


def error_handler(error_message: str):
  """A decorator that intercepts exceptions raised by the decorated function,
  applies structural pattern matching to handle known exceptions, and
  raises a default internal server error if not matched."""

  def decorator(func):
    @wraps(func)
    async def wrapper(self, *args, **kwargs):
      try:
        return await func(self, *args, **kwargs)
      except Exception as e:
        logger.error(f"Error in {func.__name__}: {error_message}", extra=self.extra_args)
        if isinstance(e, HTTPError):
          e.extra_args = {**getattr(e, "extra_args", {}), **self.extra_args}
          raise e
        elif isinstance(e, ValidationError):
          str_errors = format_validation_errors_to_string(e.errors())
          raise HTTPUnprocessableEntityError(details=", ".join(str_errors), extra_args=self.extra_args) from e
        else:
          stacktrace = traceback.format_exception(type(e), e, e.__traceback__)
          raise InternalServerError(details=error_message, extra_args=self.extra_args, stacktrace=stacktrace) from e

    return wrapper

  return decorator
