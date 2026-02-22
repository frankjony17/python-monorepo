from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from database.config import db_settings
from database.database import sessionmanager


@asynccontextmanager
async def lifespan(_: FastAPI):
  sessionmanager.init(db_settings.postgres.url, db_settings.postgres.max_pool_size)
  logger.info("[+] Database initialized")
  yield
  await sessionmanager.close()
  logger.info("[*] Database closed")
