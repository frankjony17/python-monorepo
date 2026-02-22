import contextlib
from collections.abc import AsyncGenerator, AsyncIterator
from typing import Any

from errors.http_errors import HTTPConflictError
from loguru import logger
from opentelemetry import trace
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from sqlalchemy.exc import IntegrityError, InvalidRequestError, OperationalError, SQLAlchemyError
from sqlalchemy.ext.asyncio import (
  AsyncConnection,
  AsyncEngine,
  AsyncSession,
  async_sessionmaker,
  create_async_engine,
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


def get_async_sql_engine(db_url: str, pool_size: int, connect_args: dict[str, Any]) -> AsyncEngine:
  return create_async_engine(
    db_url,
    future=True,
    pool_pre_ping=True,
    echo=False,
    pool_size=pool_size,
    connect_args=connect_args,
  )


def get_async_sessionmaker(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
  return async_sessionmaker(engine, autoflush=False, class_=AsyncSession, expire_on_commit=False)


class DatabaseSessionManager:
  _instance = None

  def __init__(self):
    self._engine: AsyncEngine | None = None
    self._sessionmaker: async_sessionmaker[AsyncSession] | None = None
    self._db_url = None

  def __new__(cls):
    if cls._instance is None:
      cls._instance = super().__new__(cls)
      cls._instance._engine = None
      cls._instance._sessionmaker = None
    return cls._instance

  def init(self, db_url: str, pool_size: int):
    self._db_url = db_url
    if "postgresql" in db_url:
      # These settings are needed to work with pgbouncer in transaction mode
      # because you can't use prepared statements in such case
      connect_args = {
        "statement_cache_size": 0,
        "prepared_statement_cache_size": 0,
      }
    else:
      connect_args = {}
    self._engine = get_async_sql_engine(self._db_url, pool_size, connect_args)
    self._sessionmaker = get_async_sessionmaker(self._engine)

    # Instrument the newly created async engine with OpenTelemetry
    SQLAlchemyInstrumentor().instrument(engine=self._engine.sync_engine, tracer_provider=trace.get_tracer_provider())

  async def close(self):
    if self._engine is None:
      raise Exception("DatabaseSessionManager is not initialized")
    await self._engine.dispose()
    self._engine = None
    self._sessionmaker = None

  @contextlib.asynccontextmanager
  async def connect(self) -> AsyncIterator[AsyncConnection]:
    if self._engine is None:
      raise OSError("DatabaseSessionManager is not initialized")
    async with self._engine.begin() as connection:
      try:
        yield connection
      except Exception:
        await connection.rollback()
        raise

  @contextlib.asynccontextmanager
  async def session(self) -> AsyncIterator[AsyncSession]:
    if self._sessionmaker is None:
      raise OSError("DatabaseSessionManager is not initialized")
    async with self._sessionmaker() as session:
      try:
        yield session
      except IntegrityError as exc:
        await session.rollback()
        logger.debug(f"IntegrityError occurred: {exc.args[0]}")
        if "ForeignKeyViolation" in exc.args[0]:
          raise HTTPConflictError(exc.args[0]) from exc
        raise HTTPConflictError(exc.args[0]) from exc
      except SQLAlchemyError as exc:
        logger.debug(f"SQLAlchemyError occurred: {str(exc)}")
        await session.rollback()
        raise HTTPConflictError(str(exc)) from exc
      finally:
        await session.close()


sessionmanager = DatabaseSessionManager()


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
  async with sessionmanager.session() as async_session:
    yield async_session


# https://docs.sqlalchemy.org/en/20/core/connections.html#sqlalchemy.engine.Connection.exec_driver_sql
async def perform_db_healthcheck(async_session: AsyncSession) -> bool:
  try:
    conn = await async_session.connection()
    # The driver or the end-user emitted raw SQL using Connection.exec_driver_sql() - caching does not apply
    result = await conn.exec_driver_sql("SELECT 1")
    return result.scalar_one() == 1
  except (InvalidRequestError, OperationalError, Exception) as e:
    logger.error(f"DatabaseError occurred: {e}")
    return False
