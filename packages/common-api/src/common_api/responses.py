from typing import Any

from errors.schemas.problem_details import ProblemDetails

responses: dict[int | str, dict[str, Any]] | None = {
  400: {
    "model": ProblemDetails,
    "description": "Bad Request",
  },
  401: {
    "model": ProblemDetails,
    "description": "Unauthorized",
  },
  403: {
    "model": ProblemDetails,
    "description": "Forbidden",
  },
  404: {
    "model": ProblemDetails,
    "description": "Not found",
  },
  406: {
    "model": ProblemDetails,
    "description": "Not acceptable",
  },
  422: {
    "model": ProblemDetails,
    "description": "Validation Error",
  },
  429: {
    "model": ProblemDetails,
    "description": "Too many requests",
  },
  500: {
    "model": ProblemDetails,
    "description": "Internal error",
  },
}
