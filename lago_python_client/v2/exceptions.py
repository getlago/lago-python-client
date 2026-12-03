from typing import Any, Optional

from lago_python_client.exceptions import LagoApiError, LagoRateLimitError


class ApiError(LagoApiError):
    """An HTTP failure from API v2, including its structured error details."""

    def __init__(
        self,
        status_code: int,
        url: Optional[str],
        response: Any,
        detail: Optional[str] = None,
        headers: Any = None,
    ):
        body = response if isinstance(response, dict) else {}
        self.code: Optional[str] = body.get("code")
        details = body.get("details", [])
        self.details: list[dict[str, Any]] = details if isinstance(details, list) else []
        super().__init__(status_code, url, response, detail or self.code or f"HTTP {status_code}", headers)


class ResponseDecodeError(ApiError):
    """A successful HTTP response that the client could not decode."""


class RateLimitError(LagoRateLimitError, ApiError):
    """A v2 HTTP 429 failure after retries are disabled or exhausted."""
