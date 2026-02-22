from common_api.api.health_router import api_router as health_api_router
from common_api.api.root_router import api_router as root_api_router
from config.base import STATIC_DIR
from config.logger import configure_logging_and_opentelemetry
from config.tracing import configure_tracing
from errors.error_handler import setup_exception_handlers
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from prometheus_fastapi_instrumentator import Instrumentator
from starlette.middleware.cors import CORSMiddleware

from communication_api.company_emails.api.routers import api_router as company_emails_router
from communication_api.config import api_config
from communication_api.employee_emails.api.routers import api_router as employee_emails_router
from communication_api.observability.api.routers import api_router as observability_emails_router


def init_api_server() -> FastAPI:
  configure_tracing(service_name=api_config.config.name, environment=api_config.config.environment)
  configure_logging_and_opentelemetry()

  fastapi = FastAPI(
    title=api_config.config.name,
    description=api_config.config.description,
    version=api_config.config.version,
    contact=api_config.config.contact,
  )

  # Set up CORS (if desired)
  fastapi.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
  )

  # Mount static directory for serving static files (e.g., favicon)
  fastapi.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

  # Include all routers
  fastapi.include_router(root_api_router)
  fastapi.include_router(health_api_router)
  fastapi.include_router(
    prefix=api_config.config.api_v1_str, router=employee_emails_router, tags=["Send Emails to Employees"]
  )
  fastapi.include_router(
    prefix=api_config.config.api_v1_str, router=company_emails_router, tags=["Send Emails to Companies"]
  )
  fastapi.include_router(
    prefix=api_config.config.api_v1_str, router=observability_emails_router, tags=["Send Emails to Observability"]
  )

  # Set up custom exception handlers
  setup_exception_handlers(fastapi)

  # Instrument FastAPI for OTEL
  FastAPIInstrumentor.instrument_app(fastapi, excluded_urls="healthcheck,metrics,openapi.json,docs,favicon.ico")
  Instrumentator().instrument(fastapi).expose(fastapi, tags=["Common"])

  return fastapi


app = init_api_server()
