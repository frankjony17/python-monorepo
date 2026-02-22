from __future__ import annotations

from typing import Any, Mapping

import httpx
from decorators import retry
from decorators.retry_decorator import RetryConfig
from errors.http_errors import HTTPConnectionError, HTTPError, HTTPTimeoutError
from httpx._types import RequestData

from http_client.config import http_settings

from .enums import RequestMethod as M
from .utils import build_url, ensure_json_serializable, validate_response


class HTTPClientAdapter:
  """
  HTTP client adapter for making HTTP requests.
  """

  def __init__(
    self,
    base_url: str,
    task: str = "unknown",
  ) -> None:
    """
    Initialize the HTTP client adapter.
    """
    self._client: httpx.AsyncClient | None = None
    self.base_url = base_url.rstrip("/")
    self.task = task

  async def _get_client(self) -> httpx.AsyncClient:
    if self._client is None:
      self._client = httpx.AsyncClient(base_url=self.base_url, timeout=http_settings.timeout)
    return self._client

  async def close(self) -> None:
    if self._client is not None:
      await self._client.aclose()
      self._client = None

  @retry(
    config=RetryConfig(
      max_attempts=http_settings.max_attempts,
      delay=http_settings.time_sleep,
      log_retries=True,
      log_level="DEBUG",
    )
  )
  async def request(
    self,
    method: M,
    path: str,
    *,
    auth: tuple[str, str] | httpx.Auth | None = None,
    headers: Mapping[str, str] | None = None,
    params: Mapping[str, Any] | None = None,
    data: RequestData | None = None,
    json: dict[str, Any] | None = None,
    files: Mapping[str, Any] | list[tuple[str, Any]] | None = None,
    return_content: bool = False,
  ) -> Any:
    url = build_url(self.base_url, path)
    json_payload = ensure_json_serializable(json) if json is not None else None

    try:
      client = await self._get_client()
      response = await client.request(
        method=method.value,
        url=url,
        auth=auth,
        headers=headers,
        params=params,
        data=data,
        json=json_payload,
        files=files,
        timeout=http_settings.timeout,
      )
    except httpx.ConnectError as e:
      raise HTTPConnectionError(f"Failed to connect to {url}: {e}") from e
    except httpx.TimeoutException as e:
      raise HTTPTimeoutError(f"Request to {url} timed out after {http_settings.timeout}s") from e
    except httpx.RequestError as e:
      raise HTTPError(status_code=500, details=f"Request to {url} failed: {e}") from e

    if 200 <= response.status_code < 300:
      if return_content:
        return response.content
      ct = response.headers.get("content-type", "").lower()
      if "application/json" in ct:
        return response.json() if response.content else None
      if response.status_code == 204:
        return None
      return response.text

    validate_response(response, url)

  async def get(
    self,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    auth: tuple[str, str] | httpx.Auth | None = None,
    return_content: bool = False,
  ) -> Any:
    return await self.request(
      M.GET,
      path,
      auth=auth,
      headers=headers,
      params=params,
      return_content=return_content,
    )

  async def post(
    self,
    path: str,
    *,
    json: dict[str, Any] | None = None,
    data: RequestData | None = None,
    files: Mapping[str, Any] | list[tuple[str, Any]] | None = None,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    auth: tuple[str, str] | httpx.Auth | None = None,
    return_content: bool = False,
  ) -> Any:
    return await self.request(
      M.POST,
      path,
      auth=auth,
      headers=headers,
      params=params,
      data=data,
      json=json,
      files=files,
      return_content=return_content,
    )

  async def put(
    self,
    path: str,
    *,
    json: dict[str, Any] | None = None,
    data: RequestData | None = None,
    files: Mapping[str, Any] | list[tuple[str, Any]] | None = None,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    auth: tuple[str, str] | httpx.Auth | None = None,
    return_content: bool = False,
  ) -> Any:
    return await self.request(
      M.PUT,
      path,
      auth=auth,
      headers=headers,
      params=params,
      data=data,
      json=json,
      files=files,
      return_content=return_content,
    )

  async def patch(
    self,
    path: str,
    *,
    json: dict[str, Any] | None = None,
    data: RequestData | None = None,
    files: Mapping[str, Any] | list[tuple[str, Any]] | None = None,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    auth: tuple[str, str] | httpx.Auth | None = None,
    return_content: bool = False,
  ) -> Any:
    return await self.request(
      M.PATCH,
      path,
      auth=auth,
      headers=headers,
      params=params,
      data=data,
      json=json,
      files=files,
      return_content=return_content,
    )

  async def delete(
    self,
    path: str,
    *,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    auth: tuple[str, str] | httpx.Auth | None = None,
  ) -> None:
    await self.request(
      M.DELETE,
      path,
      auth=auth,
      headers=headers,
      params=params,
      return_content=False,
    )
