from common_schemas.base_enum import BaseEnum


class SortOrder(BaseEnum):
  """
  Order of the items listed

  - asc: Ascending order
  - desc: Descending order
  """

  ASC = "asc"
  DESC = "desc"
