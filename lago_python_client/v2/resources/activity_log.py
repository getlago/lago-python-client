"""ActivityLog operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ActivityLogClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /activity_logs."""
        return self._request("GET", "/activity_logs", models.ActivityLogsPaginated, options=options, timeout=timeout)

    def find(
        self, activity_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ActivityLogObject:
        """GET /activity_logs/{activity_id}."""
        return self._request(
            "GET",
            "/activity_logs/{activity_id}",
            models.ActivityLog,
            result_key="activity_log",
            options=options,
            timeout=timeout,
            activity_id=activity_id,
        )
