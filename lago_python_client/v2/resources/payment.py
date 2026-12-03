"""Payment operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PaymentClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /payments."""
        return self._request("GET", "/payments", models.PaymentsPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.PaymentCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PaymentObject:
        """POST /payments."""
        return self._request(
            "POST",
            "/payments",
            models.Payment,
            input_object=input_object,
            body_root="payment",
            result_key="payment",
            timeout=timeout,
        )

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PaymentObject:
        """GET /payments/{lago_id}."""
        return self._request(
            "GET",
            "/payments/{lago_id}",
            models.Payment,
            result_key="payment",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )
