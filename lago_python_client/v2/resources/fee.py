"""Fee operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class FeeClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /fees."""
        return self._request("GET", "/fees", models.FeesPaginated, options=options, timeout=timeout)

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.FeeObject:
        """GET /fees/{lago_id}."""
        return self._request(
            "GET", "/fees/{lago_id}", models.Fee, result_key="fee", options=options, timeout=timeout, lago_id=lago_id
        )

    def update(
        self,
        input_object: Union[models.FeeUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeeObject:
        """PUT /fees/{lago_id}."""
        return self._request(
            "PUT",
            "/fees/{lago_id}",
            models.Fee,
            input_object=input_object,
            body_root="fee",
            result_key="fee",
            timeout=timeout,
            lago_id=lago_id,
        )

    def patch(
        self,
        input_object: Union[models.FeeUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeeObject:
        """PATCH /fees/{lago_id}."""
        return self._request(
            "PATCH",
            "/fees/{lago_id}",
            models.Fee,
            input_object=input_object,
            body_root="fee",
            result_key="fee",
            timeout=timeout,
            lago_id=lago_id,
        )

    def destroy(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.FeeObject:
        """DELETE /fees/{lago_id}."""
        return self._request(
            "DELETE", "/fees/{lago_id}", models.Fee, result_key="fee", timeout=timeout, lago_id=lago_id
        )
