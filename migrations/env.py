from __future__ import annotations

import asyncio
from enum import Enum
from logging.config import fileConfig
from pathlib import Path
from typing import Iterable

from alembic import context
from config.logger import configure_logging_and_opentelemetry
from database.config import db_settings
from loguru import logger
from sqlalchemy import pool, text
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from sqlalchemy.schema import SchemaItem
from sqlalchemy.sql.schema import MetaData

from migrations.metadata_map import METADATA_MAP


class SQLAlchemyObjTypeEnum(Enum):
  SCHEMA = "schema"
  TABLE = "table"
  COLUMN = "column"
  INDEX = "index"
  UNIQUE_CONSTRAINT = "unique_constraint"
  FOREIGN_KEY_CONSTRAINT = "foreign_key_constraint"


EXCLUDE_TABLES = db_settings.postgres.exclude_tables
REPO_ROOT = Path(__file__).resolve().parents[1]  # <repo>/migrations/.. = <repo>/

# Alembic Config object, which provides access to the values within the .ini file in use.
config = context.config

if config.config_file_name is not None:
  fileConfig(config.config_file_name)
  configure_logging_and_opentelemetry()

db_url = config.get_main_option("sqlalchemy.url") or db_settings.postgres.url
config.set_main_option("sqlalchemy.url", db_url)


def _get_db_schema() -> str:
  xargs = context.get_x_argument(as_dictionary=True)
  schema = xargs.get("schema")

  if not schema:
    raise SystemExit("No schema specified. Use -x schema=...")
  if schema not in METADATA_MAP:
    valid = ", ".join(sorted(METADATA_MAP.keys()))
    raise SystemExit(f"Unknown -x schema={schema!r}. Use one of: {valid}")
  return schema


def _filter_db_objects(
  _object: SchemaItem, name: str | None, type_: str, _flag: bool, _related_object: SchemaItem | None
) -> bool:
  if type_ == SQLAlchemyObjTypeEnum.TABLE:
    return name not in EXCLUDE_TABLES
  if type_ == SQLAlchemyObjTypeEnum.INDEX and name is not None and name.startswith("idx") and name.endswith("geom"):
    return False
  return True


def _disable_naming_convention(schema: str) -> None:
  entry = METADATA_MAP[schema]
  if entry.get("disable_naming_convention"):
    for md in entry["metadata"]:
      md.naming_convention = {}


def _get_common_config(schema: str) -> dict:
  entry = METADATA_MAP[schema]
  metadata: Iterable[MetaData] = entry["metadata"]
  # branch: str = entry.get("branch_label", schema)
  version_table: str = entry.get("version_table", "alembic_version")

  return dict(
    target_metadata=metadata,
    include_schemas=True,
    compare_type=True,
    compare_server_default=True,
    render_as_batch=False,
    version_table=version_table,
    version_table_schema=schema,
    # tag=branch,
    include_object=_filter_db_objects,
  )


def _configure_offline():
  schema = _get_db_schema()
  _disable_naming_convention(schema)
  common = _get_common_config(schema)
  context.configure(url=db_url, literal_binds=True, dialect_opts={"paramstyle": "named"}, **common)


def _configure_online(connection: Connection):
  schema = _get_db_schema()
  _disable_naming_convention(schema)
  common = _get_common_config(schema)
  context.configure(connection=connection, **common)


def run_migrations_offline() -> None:
  _configure_offline()

  with context.begin_transaction():
    context.run_migrations()


async def _run_migrations_online_async():
  engine: AsyncEngine = create_async_engine(db_url, poolclass=pool.NullPool)

  async with engine.connect() as async_conn:

    def do_migrations(sync_conn: Connection):
      _configure_online(sync_conn)
      schema = _get_db_schema()

      with context.begin_transaction():
        schema_check = text(f"SELECT schema_name FROM information_schema.schemata WHERE schema_name = '{schema}'")
        if not sync_conn.execute(schema_check).fetchone():
          context.execute(f"CREATE SCHEMA {schema}")

        context.execute(f"SET search_path TO {schema}")
        logger.info("[+] Start running migrations")

        context.run_migrations()
        logger.info("[+] Migrations performed successfully")

    await async_conn.run_sync(do_migrations)

  await engine.dispose()


def run_migrations_online():
  asyncio.run(_run_migrations_online_async())


if context.is_offline_mode():
  run_migrations_offline()
else:
  run_migrations_online()
