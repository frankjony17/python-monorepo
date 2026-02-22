"""
HTTP utilities for request/response handling and validation.
"""

from __future__ import annotations

import json
import traceback
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from errors.http_errors import (
  HTTPBadRequestError,
  HTTPConflictError,
  HTTPError,
  HTTPForbiddenError,
  HTTPNotFoundError,
  HTTPUnauthorizedError,
  HTTPUnprocessableEntityError,
)
from httpx import Response
from loguru import logger


def ensure_json_serializable(data: Any) -> Any:
  """
  Recursively coerce values into JSON-serialisable shapes.
  """
  if data is None:
    return None
  if isinstance(data, (str, int, float, bool)):
    return data
  if isinstance(data, (date, datetime)):
    return data.isoformat()
  if isinstance(data, Decimal):
    return str(data)
  if isinstance(data, set):
    return [ensure_json_serializable(x) for x in data]
  if isinstance(data, tuple):
    return [ensure_json_serializable(x) for x in data]
  if isinstance(data, list):
    return [ensure_json_serializable(x) for x in data]
  if isinstance(data, dict):
    return {str(k): ensure_json_serializable(v) for k, v in data.items()}
  if isinstance(data, Exception):
    return {"type": type(data).__name__, "message": str(data), "args": [ensure_json_serializable(a) for a in data.args]}
  try:
    json.dumps(data)
    return data
  except Exception:
    return str(data)


def convert_error_to_json_serializable(error: Exception) -> dict[str, Any]:
  return {
    "type": type(error).__name__,
    "message": str(error),
    "traceback": traceback.format_exc(),
  }


def build_url(base_url: str, path: str) -> str:
  return f"{base_url.rstrip('/')}/{path.lstrip('/')}"


def format_headers(headers: dict[str, str]) -> dict[str, str]:
  sensitive = {"authorization", "cookie", "x-api-key", "x-auth-token", "x-api-token"}
  return {k: "[REDACTED]" if k.lower() in sensitive else v for k, v in headers.items()}


def _get_error_details(response: Response) -> str:
  """
  Extract best-effort error details.
  """
  ct = response.headers.get("content-type", "").lower()
  try:
    if "application/json" in ct:
      body = response.json()
      return json.dumps(body, ensure_ascii=False)
  except Exception:
    pass
  try:
    return response.text
  except Exception:
    return '{"error":"Error parsing response body"}'


def validate_response(response: Response, url: str) -> None:
  """
  Map HTTP status codes to domain-specific exceptions.
  Raises an exception; does not return.
  """
  status = response.status_code
  details = _get_error_details(response)

  if status == 400:
    logger.error(f"Bad request - URL: {url}", details=details)
    raise HTTPBadRequestError(details=_get_error_details(response))
  if status == 401:
    logger.error(f"Unauthorized - URL: {url}", details=details)
    raise HTTPUnauthorizedError(details=details)
  if status == 403:
    logger.error(f"Forbidden - URL: {url}", details=details)
    raise HTTPForbiddenError(details=details)
  if status == 404:
    logger.error(f"Not found - URL: {url}", details=details)
    raise HTTPNotFoundError(details=details)
  if status == 409:
    logger.error(f"Conflict - URL: {url}", details=details)
    raise HTTPConflictError(details=details)
  if status == 422:
    logger.error(f"Unprocessable entity - URL: {url}", details=details)
    raise HTTPUnprocessableEntityError(details=details)

  # Generic 4xx/5xx
  if 400 <= status < 600:
    logger.error(f"HTTP {status} error - URL: {url}", details=details)
    raise HTTPError(status_code=status, details=details)

  # Should not reach here for 1xx/3xx when caller expects errors only
  logger.error(f"Unexpected status {status} - URL: {url}", details=details)
  raise HTTPError(status_code=status, details=details)
