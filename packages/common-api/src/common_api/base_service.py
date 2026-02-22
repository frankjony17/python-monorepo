from dataclasses import dataclass, field
from typing import TypeVar

from database.dependencies import AsyncSessionDependency
from decorators.decorator_metaclass import DecoratorMetaclass
from decorators.exception_decorator import ExceptionsWrapperConfig
from decorators.logger_decorator import LogWrapperConfig

T = TypeVar("T")


@dataclass
class BaseService(metaclass=DecoratorMetaclass):
  """
  BaseService class provides the base structure for service classes in your application.
  It has a class method 'query_result' which can be used to obtain the result of a query
  or raise an exception if the result is empty or null.
  """

  session: AsyncSessionDependency

  # Decorators
  log_wrapper_config: LogWrapperConfig = field(
    default_factory=lambda: LogWrapperConfig(
      enabled=True,
      log_entry=True,
      log_exit=True,
      log_error=True,
      log_level="INFO",
    )
  )
  exceptions_wrapper_config: ExceptionsWrapperConfig = field(
    default_factory=lambda: ExceptionsWrapperConfig(enabled=True, log_exceptions=True)
  )
