"""
Global fixtures shared by the whole suite.
"""

import pytest
import asyncio


@pytest.fixture(scope="session")
def anyio_backend():
  """pytest-asyncio / anyio event-loop backend (auto)."""
  return "asyncio"


@pytest.fixture(scope="session")
def event_loop():
  """
  Provide a session-wide event-loop so async tests don’t create one
  per function.
  """
  loop = asyncio.new_event_loop()
  yield loop
  loop.close()
