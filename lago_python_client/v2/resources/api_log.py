"""ApiLog operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ApiLogClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /api_logs."""
        return self._request("GET", "/api_logs", models.ApiLogsPaginated, options=options, timeout=timeout)

    def find(
        self, request_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ApiLogObject:
        """GET /api_logs/{request_id}."""
        return self._request(
            "GET",
            "/api_logs/{request_id}",
            models.ApiLog,
            result_key="api_log",
            options=options,
            timeout=timeout,
            request_id=request_id,
        )
