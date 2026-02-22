import pytest
from decorators.decorator_metaclass import DecoratorMetaclass
from decorators.exception_decorator import ExceptionsWrapperConfig
from decorators.logger_decorator import LogWrapperConfig
from decorators.retry_decorator import RetryConfig
from decorators.timeit_decorator import TimeItConfig


class Dummy(metaclass=DecoratorMetaclass):
  """
  A class whose methods will be auto-decorated by the metaclass.
  We enable only `retry` so we can assert its side-effects.
  """

  retry_config = RetryConfig(enabled=True, max_attempts=2, delay=0)
  time_it_config = TimeItConfig(enabled=False)
  log_wrapper_config = LogWrapperConfig(enabled=False)
  exceptions_wrapper_config = ExceptionsWrapperConfig(enabled=False)

  def __init__(self):
    self.attempts = 0

  async def unstable(self) -> str:  # will be wrapped
    self.attempts += 1
    if self.attempts == 1:
      raise RuntimeError("first call fails")
    return "done"


@pytest.mark.asyncio
async def test_metaclass_applies_retry():
  dummy = Dummy()
  # Because retry max_attempts = 2, second call should succeed
  result = await dummy.unstable()

  assert result == "done"
  # Method really executed twice (1 failure, then success)
  assert dummy.attempts == 2
