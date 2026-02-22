# IMPORTANT: Set metadata schema BEFORE any models are imported
# This must happen first to ensure all models use the correct schema
from database.base.base_model import BaseOrmModel
from database.utils import CONVENTION
from sqlalchemy import MetaData

from documents_api.config import api_config as gs

# Override the metadata schema with the API-specific schema
schema_name = gs.postgres.db_schema
documents_api_metadata = MetaData(naming_convention=CONVENTION, schema=schema_name)
# Replace BaseOrmModel's metadata so models use the correct schema
BaseOrmModel.metadata = documents_api_metadata

documents_api_metadata = BaseOrmModel.metadata

__all__ = ["documents_api_metadata"]
