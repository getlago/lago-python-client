"""SecurityLog operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class SecurityLogClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /security_logs."""
        return self._request("GET", "/security_logs", models.SecurityLogsPaginated, options=options, timeout=timeout)

    def find(
        self, log_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.SecurityLogObject:
        """GET /security_logs/{log_id}."""
        return self._request(
            "GET",
            "/security_logs/{log_id}",
            models.SecurityLog,
            result_key="security_log",
            options=options,
            timeout=timeout,
            log_id=log_id,
        )
