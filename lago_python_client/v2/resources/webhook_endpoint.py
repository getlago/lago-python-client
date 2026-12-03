"""WebhookEndpoint operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class WebhookEndpointClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /webhook_endpoints."""
        return self._request(
            "GET", "/webhook_endpoints", models.WebhookEndpointsPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.WebhookEndpointCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.WebhookEndpointObject:
        """POST /webhook_endpoints."""
        return self._request(
            "POST",
            "/webhook_endpoints",
            models.WebhookEndpoint,
            input_object=input_object,
            body_root="webhook_endpoint",
            result_key="webhook_endpoint",
            options=options,
            timeout=timeout,
        )

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.WebhookEndpointObject:
        """GET /webhook_endpoints/{lago_id}."""
        return self._request(
            "GET",
            "/webhook_endpoints/{lago_id}",
            models.WebhookEndpoint,
            result_key="webhook_endpoint",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def update(
        self,
        input_object: Union[models.WebhookEndpointUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.WebhookEndpointObject:
        """PUT /webhook_endpoints/{lago_id}."""
        return self._request(
            "PUT",
            "/webhook_endpoints/{lago_id}",
            models.WebhookEndpoint,
            input_object=input_object,
            body_root="webhook_endpoint",
            result_key="webhook_endpoint",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def patch(
        self,
        input_object: Union[models.WebhookEndpointUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.WebhookEndpointObject:
        """PATCH /webhook_endpoints/{lago_id}."""
        return self._request(
            "PATCH",
            "/webhook_endpoints/{lago_id}",
            models.WebhookEndpoint,
            input_object=input_object,
            body_root="webhook_endpoint",
            result_key="webhook_endpoint",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def destroy(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.WebhookEndpointObject:
        """DELETE /webhook_endpoints/{lago_id}."""
        return self._request(
            "DELETE",
            "/webhook_endpoints/{lago_id}",
            models.WebhookEndpoint,
            result_key="webhook_endpoint",
            timeout=timeout,
            lago_id=lago_id,
        )
