import os

from config.base import STATIC_DIR
from errors.schemas.problem_details import ProblemDetails
from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter()


@router.get(
  "/",
  responses={
    200: {"description": "Welcome to the Core API. For more information, read the documentation in /docs or /redoc"},
    400: {"model": ProblemDetails, "description": "Bad Request"},
    401: {"model": ProblemDetails, "description": "Unauthorized"},
    403: {"model": ProblemDetails, "description": "Forbidden"},
    404: {"model": ProblemDetails, "description": "Not found"},
    406: {"model": ProblemDetails, "description": "Not acceptable"},
    429: {"model": ProblemDetails, "description": "Too many requests"},
    500: {"model": ProblemDetails, "description": "Internal error"},
  },
  tags=["Common"],
  summary="Home page for this API",
  response_model_by_alias=True,
  include_in_schema=False,
)
async def start_welcome():
  """Welcome to the core api"""
  return "Welcome to the Core API. For more information, read the documentation in /docs or /redoc"


@router.get("/favicon.ico", include_in_schema=False)
async def favicon():
  return FileResponse(os.path.join(STATIC_DIR, "favicon.ico"))
