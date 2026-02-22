import logging
import sys

from loguru import logger
from opentelemetry import trace
from opentelemetry.instrumentation.logging import LoggingInstrumentor

# == CUSTOM LOGGING HANDLER ==


class InterceptHandler(logging.Handler):
  """
  A handler that intercepts standard-library logs and re-emits them through Loguru,
  optionally adding trace context from the active OpenTelemetry span.
  """

  def emit(self, record: logging.LogRecord) -> None:
    """
    Intercepts log messages from the standard logging library and forwards them to Loguru.
    Includes optional trace context from the active OpenTelemetry span.

    :param record: The standard library log record to intercept.
    """
    # Determine the appropriate Loguru level from the record's level name or level number
    try:
      level = logger.level(record.levelname).name
    except ValueError:
      level = str(record.levelno)

    # Calculate how far to step back in the stack so Loguru references the original caller
    frame = logging.currentframe()
    depth = 2  # This function + caller
    while frame and frame.f_code.co_filename == logging.__file__:
      frame = frame.f_back  # type: ignore
      depth += 1

    # Retrieve the current OpenTelemetry span context
    span = trace.get_current_span()
    if span:
      ctx = span.get_span_context()
      trace_id = format(ctx.trace_id, "032x")
      span_id = format(ctx.span_id, "016x")
    else:
      trace_id = None
      span_id = None

    # Construct a log message that includes OpenTelemetry trace IDs if available
    message = record.getMessage()
    if trace_id and span_id:
      message += f" trace_id={trace_id} span_id={span_id}"

    # Emit the log record through Loguru, preserving the original exception info
    logger.opt(depth=depth, exception=record.exc_info).log(level, message)


# == FILTERS ==


class HealthCheckFilter(logging.Filter):
  """
  Suppress /healthcheck 200 OK entries from access logs.
  """

  def filter(self, record: logging.LogRecord) -> bool:
    message = record.getMessage()
    return not (" /healthcheck " in message and " 200" in message)


class SwaggerFilter(logging.Filter):
  """
  Suppress /docs 200 OK entries from access logs.
  """

  def filter(self, record: logging.LogRecord) -> bool:
    message = record.getMessage()
    return not (" /docs " in message and " 200" in message)


# == CONFIGURE LOGGING & OPENTELEMETRY ==


def configure_logging_and_opentelemetry() -> None:
  """
  Configures OpenTelemetry's LoggingInstrumentor and sets up Loguru to emit
  logs through Python's standard logging so they can include OTEL trace context.
  """
  # 1. Instrument the standard Python logging with OpenTelemetry
  try:
    LoggingInstrumentor().instrument(set_logging_format=True)
    logger.info("Logging instrumented successfully.")
  except Exception as e:
    logger.error(f"Error instrumenting logging: {e}. Skipping logging instrumentation.")

  # 2. Direct standard logging to our InterceptHandler
  logging.basicConfig(handlers=[InterceptHandler()], level=logging.NOTSET)

  # 3. Remove Loguru's default handlers to avoid duplicates
  logger.remove()

  # 4. Add a new Loguru sink that prints to stdout (adjust format as needed)
  logger.add(
    sys.stdout,
    format=(
      "<green>{time:YYYY-MM-DD HH:mm:ss}</green> "
      "| <level>{level: <8}</level> "
      "| <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> "
      "- <level>{message}</level>"
    ),
    level="DEBUG",
  )

  # Override Uvicorn's loggers
  for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
    logging.getLogger(name).handlers = [InterceptHandler()]

  # Add the HealthCheckFilter only to access logs
  logging.getLogger("uvicorn.access").addFilter(HealthCheckFilter())
  logging.getLogger("uvicorn.access").addFilter(SwaggerFilter())

  # Set log levels for specific loggers
  logging.getLogger("httpx").setLevel(logging.INFO)
  logging.getLogger("httpcore").setLevel(logging.INFO)
  # Redirect SQLAlchemy logs
  logging.getLogger("sqlalchemy.engine").handlers = [InterceptHandler()]
  logging.getLogger("sqlalchemy.pool").handlers = [InterceptHandler()]
  logging.getLogger("sqlalchemy.engine.Engine").handlers = [InterceptHandler()]
  # Redirect Alembic logs
  logging.getLogger("alembic.runtime.migration").handlers = [InterceptHandler()]
