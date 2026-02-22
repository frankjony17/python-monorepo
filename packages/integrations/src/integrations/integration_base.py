from __future__ import annotations

from collections.abc import Mapping, MutableMapping, Sequence
from dataclasses import dataclass, field
from typing import Any, Generic, TypeVar

from http_client import HTTPClientAdapter, RequestMethod

T_co = TypeVar("T_co", covariant=True)  # Return payload item type

DEFAULT_LIMIT = 100


@dataclass(slots=True)
class BaseIntegration(Generic[T_co]):
  """A reusable helper for paginated endpoints."""

  http: HTTPClientAdapter
  _default_limit: int = field(default=DEFAULT_LIMIT, repr=False)
  task: str = field(default="unknown", repr=False)

  async def fetch_paginated_data(
    self,
    path: str,
    params: Mapping[str, Any] | None = None,
    *,
    id_key: str | None = None,
    response_key: str | None = None,
  ) -> list[T_co]:
    """Fetch *all* pages and return a flat list.

    Args:
        path: Endpoint path relative to the service base-url.
        params: Immutable mapping of query params.
        id_key: Optional key pointing to a list of IDs to slice on the client side.
        response_key: Key extracting the data array when the response is an object.

    Returns:
        A list containing every item from every page.
    """
    params = dict(params or {})  # promote to mutable copy
    skip = int(params.get("skip", 0))
    limit = int(params.get("limit", self._default_limit))
    params["limit"] = limit

    ids = ()  # empty tuple means server‑side pagination
    if id_key and id_key in params:
      ids = params[id_key]
      if not isinstance(ids, Sequence):
        raise TypeError(f"'{id_key}' must be a sequence of IDs, got {type(ids).__name__}")

    aggregated: list[T_co] = []

    while True:
      if ids:
        slice_ids = self._slice_ids(ids, skip, limit)
        if not slice_ids:
          break  # finished client-side slices
        if id_key is not None:
          params[id_key] = list(slice_ids)  # shallow copy is fine
      else:
        params["skip"] = skip

      page = await self._perform_request(path, params)
      extracted = self._process_page(page, response_key=response_key)
      aggregated.extend(extracted)

      # stop when fewer than *limit* items were returned (no more pages)
      if len(extracted) < limit:
        break
      skip += limit

    return aggregated

  async def _perform_request(self, path: str, params: MutableMapping[str, Any]) -> Any:  # noqa: D401
    """Perform the HTTP GET request - can be overridden for custom auth."""
    return await self.http.request(path=path, method=RequestMethod.GET, params=params)

  def _process_page(self, page: Any, *, response_key: str | None = None) -> list[T_co]:  # noqa: D401
    """Extract the data list from a raw page response.

    Subclasses can override to add validation or transformation logic.
    """

    if isinstance(page, Mapping):
      if response_key:
        data = page.get(response_key, [])
        if not isinstance(data, list):
          raise ValueError(f"Expected '{response_key}' to be a list, got {type(data).__name__} instead")
        return data

    if not isinstance(page, list):
      raise ValueError("Unexpected payload shape - expected list or mapping")

    return page

  def _slice_ids(self, ids: Sequence[Any], start: int, limit: int) -> Sequence[Any]:
    """Return a *view* of *ids* without copying when possible."""
    return ids[start : start + limit]
