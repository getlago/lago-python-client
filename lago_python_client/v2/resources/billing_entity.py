"""BillingEntity operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class BillingEntityClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /billing_entities."""
        return self._request(
            "GET", "/billing_entities", models.BillingEntitiesPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.BillingEntityCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillingEntityObject:
        """POST /billing_entities."""
        return self._request(
            "POST",
            "/billing_entities",
            models.BillingEntity,
            input_object=input_object,
            body_root="billing_entity",
            result_key="billing_entity",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.BillingEntityObject:
        """GET /billing_entities/{code}."""
        return self._request(
            "GET",
            "/billing_entities/{code}",
            models.BillingEntity,
            result_key="billing_entity",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.BillingEntityUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillingEntityObject:
        """PUT /billing_entities/{code}."""
        return self._request(
            "PUT",
            "/billing_entities/{code}",
            models.BillingEntity,
            input_object=input_object,
            body_root="billing_entity",
            result_key="billing_entity",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.BillingEntityUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillingEntityObject:
        """PATCH /billing_entities/{code}."""
        return self._request(
            "PATCH",
            "/billing_entities/{code}",
            models.BillingEntity,
            input_object=input_object,
            body_root="billing_entity",
            result_key="billing_entity",
            timeout=timeout,
            code=code,
        )
