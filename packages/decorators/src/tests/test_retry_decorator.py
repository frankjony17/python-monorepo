import pytest
from decorators.retry_decorator import RetryConfig, retry


@pytest.mark.asyncio
async def test_retry_decorator_retries_and_succeeds():
  """
  The wrapped function fails twice, then returns 'ok'.
  The decorator should retry according to RetryConfig and
  eventually return the final value.
  """
  calls = {"n": 0}

  @retry(RetryConfig(enabled=True, max_attempts=3, delay=0, log_retries=False))
  async def sometimes_fails() -> str:
    calls["n"] += 1
    if calls["n"] < 3:
      raise ValueError("boom")
    return "ok"

  result = await sometimes_fails()

  # ➊ result propagated
  assert result == "ok"
  # ➋ function executed exactly 3 times (2 failures + 1 success)
  assert calls["n"] == 3
