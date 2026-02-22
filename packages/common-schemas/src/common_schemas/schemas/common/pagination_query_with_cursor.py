from __future__ import annotations

from pydantic import BaseModel, Field


class PaginationQueryWithCursor(BaseModel):
  limit: int = Field(10, description="Maximum number of items to be returned at the same time", ge=0, le=100)
  starting_after: str | None = Field(
    None,
    description="Cursor to fetch the next page of items starting after the given object ID.",
  )
  ending_before: str | None = Field(
    None,
    description="Cursor to fetch the previous page of items ending before the given object ID.",
  )

  @classmethod
  def get_pagination_cursor(cls, object_list: list[str], limit: int = 10, skip: int = 0) -> PaginationQueryWithCursor:
    """
    Converts limit/skip pagination to starting_after and ending_before.

    Args:
        object_list: List of object IDs in the correct order.

    Returns:
        None
    """
    if not object_list:
      return cls(starting_after=None, ending_before=None, limit=limit)

    total_objects = len(object_list)

    starting_after = None
    ending_before = None

    if skip > 0:
      # Set starting_after to the object at index `skip - 1`
      if skip - 1 < total_objects:
        starting_after = object_list[skip - 1]
      else:
        raise ValueError("Skip value exceeds the number of available objects.")

    if skip + limit < total_objects:
      # Set ending_before to the object at index `skip + limit`
      ending_before = object_list[skip + limit]

    return cls(starting_after=starting_after, ending_before=ending_before, limit=limit)
