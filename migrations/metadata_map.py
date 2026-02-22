from pathlib import Path
from types import ModuleType
from typing import Any


def get_location(package: ModuleType) -> str:
  """
  Given a Python package, return the absolute path to its migrations/versions folder.

  Package structure: apis/<api-name>/src/<package_name>/__init__.py
  Migrations location: apis/<api-name>/migrations/versions
  """
  pkg_path = Path(package.__file__).resolve().parent
  # Go up 3 levels: <package_name> -> src -> <api-name>
  api_root = pkg_path.parent.parent
  return str(api_root / "migrations" / "versions")


def _build_metadata_map() -> dict[str, dict[str, Any]]:
  """
  Build the METADATA_MAP dynamically, only including modules that are available.

  This allows migrations to run in containers that only have access to specific APIs,
  without failing due to ModuleNotFoundError for other APIs.
  """
  metadata_map: dict[str, dict[str, Any]] = {}

  # documents_api
  try:
    import documents_api

    metadata_map["documents_api"] = {
      "metadata": [documents_api.documents_api_metadata],
      "location": get_location(documents_api),
      "disable_naming_convention": False,
    }
  except ModuleNotFoundError:
    pass

  return metadata_map


"""
METADATA_MAP defines the mapping between database schemas and their corresponding SQLAlchemy metadata.

Each entry in METADATA_MAP is keyed by the schema name and contains:

- metadata: List of SQLAlchemy MetaData objects containing table definitions
- location: Path to the migrations folder for that schema
- disable_naming_convention: Optional boolean to disable SQLAlchemy naming conventions

This mapping is used by Alembic to:
1. Determine which tables belong to which schema
2. Find migration scripts in the correct location
3. Configure schema-specific settings like naming conventions
4. Track migration versions per schema

Example usage:
    alembic -x schema=calendar_api upgrade head
"""

METADATA_MAP = _build_metadata_map()
