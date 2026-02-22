from common_schemas.base_enum import BaseEnum


class SortKey(BaseEnum):
  """
  Key to sort by

  - created_at: Created at
  - updated_at: Updated at
  """

  CREATED_AT = "created_at"
  UPDATED_AT = "updated_at"
  POSTED_AT = "posted_at"
