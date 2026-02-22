import logging
from typing import Literal

from loguru import logger
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, SpanExporter, SpanExportResult
from opentelemetry.trace import Span


class ErrorHandlingSpanExporter(SpanExporter):
  def __init__(self, exporter: SpanExporter):
    self._exporter = exporter

  def export(self, spans: list[Span]) -> SpanExportResult:
    try:
      return self._exporter.export(spans)
    except Exception as e:
      logger.error(f"Failed to export spans to OpenTelemetry collector: {e}")
      # Return SUCCESS to prevent retries and further error spam
      return SpanExportResult.SUCCESS

  def shutdown(self) -> None:
    try:
      self._exporter.shutdown()
    except Exception as e:
      logger.error(f"Error shutting down span exporter: {e}")

  def force_flush(self, timeout_millis: int = 30000) -> bool:
    try:
      if hasattr(self._exporter, "force_flush"):
        return self._exporter.force_flush(timeout_millis)
      return True
    except Exception as e:
      logger.error(f"Error force flushing span exporter: {e}")
      return False


def configure_tracing(
  service_name: str = "fastapi-service",
  environment: Literal["local", "development", "staging", "demo", "production"] = "local",
):
  """Configure OpenTelemetry tracing for the application."""

  # Only configure tracing in non-local environments
  if environment == "local":
    logger.info("Tracing is disabled in local environment.")
    return

  try:
    logger.info(f"Configuring tracing for service: {service_name} in environment: {environment}")

    # Configure OpenTelemetry SDK logger to suppress export errors
    # The SDK logs export failures to its internal logger, which we intercept
    otel_logger = logging.getLogger("opentelemetry.sdk._shared_internal")
    otel_logger.setLevel(logging.CRITICAL)  # Suppress ERROR level logs from SDK

    # Create a Resource with service name for better observability
    resource = Resource.create({"service.name": service_name})

    # Set up a TracerProvider and attach an exporter
    tracer_provider = TracerProvider(resource=resource)
    trace.set_tracer_provider(tracer_provider)

    # Use OTLP exporter wrapped with error handling
    otlp_exporter = OTLPSpanExporter()
    error_handling_exporter = ErrorHandlingSpanExporter(otlp_exporter)
    span_processor = BatchSpanProcessor(error_handling_exporter)
    tracer_provider.add_span_processor(span_processor)
  except Exception as e:
    logger.error(f"Error configuring tracing: {e}. Skipping tracing configuration.")
