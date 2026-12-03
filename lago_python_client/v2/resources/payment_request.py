"""PaymentRequest operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PaymentRequestClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /payment_requests."""
        return self._request(
            "GET", "/payment_requests", models.PaymentRequestsPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.PaymentRequestCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PaymentRequestObject:
        """POST /payment_requests."""
        return self._request(
            "POST",
            "/payment_requests",
            models.PaymentRequest,
            input_object=input_object,
            body_root="payment_request",
            result_key="payment_request",
            timeout=timeout,
        )

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PaymentRequestObject:
        """GET /payment_requests/{lago_id}."""
        return self._request(
            "GET",
            "/payment_requests/{lago_id}",
            models.PaymentRequest,
            result_key="payment_request",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )
