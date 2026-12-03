"""PaymentReceipt operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PaymentReceiptClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /payment_receipts."""
        return self._request(
            "GET", "/payment_receipts", models.PaymentReceiptsPaginated, options=options, timeout=timeout
        )

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PaymentReceiptObject:
        """GET /payment_receipts/{lago_id}."""
        return self._request(
            "GET",
            "/payment_receipts/{lago_id}",
            models.PaymentReceipt,
            result_key="payment_receipt",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def resend_email(
        self,
        lago_id: str,
        input_object: Optional[Union[models.ResendEmailInput, Mapping[str, Any]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> None:
        """POST /payment_receipts/{lago_id}/resend_email."""
        return self._request(
            "POST",
            "/payment_receipts/{lago_id}/resend_email",
            None,
            input_object=input_object,
            timeout=timeout,
            lago_id=lago_id,
        )
