import json
import re
from collections.abc import Mapping, Sequence
from typing import Any, Optional, Type, TypeVar, Union
from urllib.parse import quote, urlencode

import httpx

from lago_python_client.base_model import BaseModel
from lago_python_client.exceptions import LagoRateLimitError
from lago_python_client.services.rate_limit import (
    emit_rate_limit_info,
    handle_rate_limit_response,
    wait_for_retry,
)
from lago_python_client.services.request import make_headers

from .exceptions import ApiError, RateLimitError, ResponseDecodeError

Input = Union[BaseModel, Mapping[str, Any], Sequence[Any]]
Query = Optional[Union[Mapping[str, Any], Sequence[tuple[str, Any]]]]
Model = TypeVar("Model", bound=BaseModel)
DEFAULT_TIMEOUT = httpx.Timeout(10.0)


def serialize(value: Any) -> Any:
    """Omit unset model attributes and preserve explicitly supplied null values."""
    if isinstance(value, BaseModel):
        return serialize(value.dict(by_alias=True, exclude_unset=True))
    if isinstance(value, Mapping):
        return {key: serialize(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serialize(item) for item in value]
    return value


def query_pairs(options: Query, prefix: Optional[str] = None) -> list[tuple[str, Any]]:
    pairs = []
    items = options.items() if isinstance(options, Mapping) else options or []
    for key, value in items:
        name = f"{prefix}[{key}]" if prefix else str(key)
        if isinstance(value, Mapping):
            pairs.extend(query_pairs(value, name))
        elif isinstance(value, (list, tuple)):
            array_key = name if name.endswith("[]") else f"{name}[]"
            pairs.extend((array_key, item) for item in value)
        elif value is not None:
            pairs.append((name, str(value).lower() if isinstance(value, bool) else value))
    return pairs


class BaseClient:
    def __init__(self, client: Any, **path_params: str):
        self.client = client
        self.path_params = path_params

    def _url(self, path: str, options: Query, identifiers: Mapping[str, str]) -> str:
        values = {**self.path_params, **identifiers}

        def replace(match: re.Match) -> str:
            value = values[match.group(1)]
            if value is None or not str(value):
                raise ValueError("Path identifiers must not be empty")
            # Rails can interpret a period as a format separator, including in metadata keys.
            return quote(str(value), safe="").replace(".", "%2E")

        url = self.client.base_api_url + re.sub(r"\{([^}]+)\}", replace, path).lstrip("/")
        pairs = query_pairs(options)
        return f"{url}?{urlencode(pairs)}" if pairs else url

    def _request(
        self,
        method: str,
        path: str,
        response_model: Optional[Type[Model]],
        *,
        input_object: Optional[Input] = None,
        body_root: Optional[str] = None,
        result_key: Optional[str] = None,
        options: Query = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        **identifiers: str,
    ) -> Any:
        url = self._url(path, options, identifiers)
        body = serialize(input_object)
        if body_root and input_object is not None:
            body = {body_root: body}
        content = json.dumps(body, allow_nan=False).encode() if body is not None else None
        attempt = 0
        config = self.client.rate_limit_retry_config
        while True:
            response = httpx.request(
                method, url, headers=make_headers(api_key=self.client.api_key), content=content, timeout=timeout
            )
            if response.status_code != 429:
                emit_rate_limit_info(response, config, method=method, url=url)
                break
            try:
                delay = handle_rate_limit_response(response, config, attempt)
            except LagoRateLimitError:
                raise self._error(response, RateLimitError) from None
            wait_for_retry(delay)
            attempt += 1

        if not response.is_success:
            raise self._error(response, ApiError)
        if not response.content.strip():
            return None
        try:
            data = response.json()
            if response_model is None:
                return data
            parsed = response_model.parse_obj(data)
        except ValueError as error:
            raise ResponseDecodeError(
                response.status_code,
                str(response.request.url),
                response.text,
                detail="Could not decode API v2 response",
                headers=response.headers,
            ) from error
        if result_key:
            return getattr(parsed, result_key)
        result = dict(parsed.__dict__)
        if "meta" in result and isinstance(result["meta"], BaseModel):
            result["meta"] = result["meta"].dict(by_alias=True, exclude_unset=True)
        return result

    @staticmethod
    def _error(response: httpx.Response, error_class: Type[ApiError]) -> ApiError:
        try:
            body = response.json()
        except ValueError:
            body = response.text
        return error_class(response.status_code, str(response.request.url), body, headers=response.headers)
