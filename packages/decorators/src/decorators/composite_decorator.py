from collections.abc import Awaitable, Callable
from typing import TypeVar

from .exception_decorator import ExceptionsWrapperConfig, exceptions_wrapper
from .logger_decorator import LogWrapperConfig, log_wrapper
from .retry_decorator import RetryConfig, retry
from .timeit_decorator import TimeItConfig, timeit

T = TypeVar("T")


def composite_decorator(
  retry_config: RetryConfig,
  time_it_config: TimeItConfig,
  log_wrapper_config: LogWrapperConfig,
  exceptions_wrapper_config: ExceptionsWrapperConfig,
):
  def apply_decorators(
    func: Callable[..., Awaitable[T]],
  ) -> Callable[..., Awaitable[T]]:
    if exceptions_wrapper_config.enabled:
      func = exceptions_wrapper(exceptions_wrapper_config)(func)
    if log_wrapper_config.enabled:
      func = log_wrapper(log_wrapper_config)(func)
    if time_it_config.enabled:
      func = timeit(time_it_config)(func)
    if retry_config.enabled:
      func = retry(retry_config)(func)
    return func

  return apply_decorators
