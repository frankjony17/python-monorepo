import traceback
from typing import Any, List

from loguru import logger
from pydantic_core import ErrorDetails

from .schemas.error import Error


def format_validation_errors(errors: list[ErrorDetails]) -> List[Error]:
  """
  Format validation errors into a list of Error objects.

  Args:
      errors: List of validation error details from Pydantic

  Returns:
      List of formatted Error objects with parameter, message, and type fields
  """
  formatted_errors: List[Error] = []

  for error_detail in errors:
    # Build field path from location components
    field_path = " -> ".join(str(location) for location in error_detail["loc"])
    field_name = field_path if field_path else None

    # Extract error message
    error_message = error_detail.get("msg", "Validation error")

    # Create Error object
    formatted_error = Error(parameter=field_name, message=error_message, type=None)
    formatted_errors.append(formatted_error)

  return formatted_errors


def format_validation_errors_to_string(errors: list[ErrorDetails]) -> list[str]:
  """
  Format validation errors into a list of human-readable error strings.

  Args:
      errors: List of validation error details from Pydantic

  Returns:
      List of formatted error strings in "field: message" format
  """
  formatted_error_strings: List[str] = []

  for error_detail in errors:
    # Build field path from location components
    field_path = " -> ".join(str(location) for location in error_detail["loc"])

    # Extract error message with fallback
    error_message = error_detail.get("msg", "Validation error")

    # Format as "field: message"
    error_string = f"{field_path}: {error_message}"
    formatted_error_strings.append(error_string)

  return formatted_error_strings


def log_error(exception: Exception, extra_args: dict[str, Any], msg: str = "Error") -> None:
  """
  Logs errors encountered during execution.
  """
  stacktrace = traceback.format_exception(type(exception), exception, exception.__traceback__)

  # Escape curly braces in the message to prevent formatting issues
  safe_msg = f"{msg}: {str(exception)}".replace("{", "{{").replace("}", "}}")

  # Log with structured data
  logger.error(safe_msg, extra={"status_code": 409, "stacktrace": stacktrace, "extra_args": extra_args})
