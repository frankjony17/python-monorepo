from common_api.api.root_router import api_router as root_api_router
from config.base import STATIC_DIR
from config.logger import configure_logging_and_opentelemetry
from config.tracing import configure_tracing
from database.lifespan import lifespan
from errors.error_handler import setup_exception_handlers
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from prometheus_fastapi_instrumentator import Instrumentator
from starlette.middleware.cors import CORSMiddleware

from documents_api.config import api_config
from documents_api.health.api.router import api_router as health_api_router
from documents_api.transaction_usage_evidence.api.router import api_router as transaction_usage_evidence_api_router


def init_api_server() -> FastAPI:
  configure_tracing(service_name=api_config.config.name, environment=api_config.config.environment)
  configure_logging_and_opentelemetry()

  fastapi = FastAPI(
    title=api_config.config.name,
    description=api_config.config.description,
    version=api_config.config.version,
    contact=api_config.config.contact,
    lifespan=lifespan,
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
  fastapi.include_router(transaction_usage_evidence_api_router)

  # Set up custom exception handlers
  setup_exception_handlers(fastapi)

  # Instrument FastAPI for OTEL
  FastAPIInstrumentor.instrument_app(fastapi, excluded_urls="healthcheck,metrics,openapi.json,docs,favicon.ico")
  Instrumentator().instrument(fastapi).expose(fastapi, tags=["Common"])

  return fastapi


app = init_api_server()
