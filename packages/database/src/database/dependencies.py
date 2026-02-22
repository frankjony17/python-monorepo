from typing import Annotated, Callable

from common_schemas.enums.sort_key import SortKey
from common_schemas.enums.sort_order import SortOrder
from common_schemas.schemas.common.sort_query import SortQuery
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.database import get_async_session

# Factories


def sort_query_factory(allowed_sort_keys: list[SortKey]) -> Callable[[SortOrder, SortKey], SortQuery]:
  """
  Returns a dependency that provides a SortQuery instance with specified allowed_sort_keys.
  """

  def dependency(
    sort_order: SortOrder = SortOrder.DESC,
    sort_key: SortKey = SortKey.CREATED_AT,
  ) -> SortQuery:
    return SortQuery(
      allowed_sort_keys=allowed_sort_keys,
      sort_order=sort_order,
      sort_key=sort_key,
    )

  return dependency


# Dependencies

SortQueryDependency = Annotated[
  SortQuery, Depends(sort_query_factory(allowed_sort_keys=[SortKey.CREATED_AT, SortKey.UPDATED_AT]))
]

AsyncSessionDependency = Annotated[AsyncSession, Depends(get_async_session)]
