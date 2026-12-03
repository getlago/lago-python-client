"""Invoice operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class InvoiceClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /invoices."""
        return self._request("GET", "/invoices", models.InvoicesPaginated, options=options, timeout=timeout)

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.InvoiceObject:
        """GET /invoices/{lago_id}."""
        return self._request(
            "GET",
            "/invoices/{lago_id}",
            models.Invoice,
            result_key="invoice",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def update(
        self,
        input_object: Union[models.InvoiceUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.InvoiceObject:
        """PUT /invoices/{lago_id}."""
        return self._request(
            "PUT",
            "/invoices/{lago_id}",
            models.Invoice,
            input_object=input_object,
            body_root="invoice",
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def patch(
        self,
        input_object: Union[models.InvoiceUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.InvoiceObject:
        """PATCH /invoices/{lago_id}."""
        return self._request(
            "PATCH",
            "/invoices/{lago_id}",
            models.Invoice,
            input_object=input_object,
            body_root="invoice",
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def destroy(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """DELETE /invoices/{lago_id}."""
        return self._request(
            "DELETE", "/invoices/{lago_id}", models.Invoice, result_key="invoice", timeout=timeout, lago_id=lago_id
        )

    def void(
        self,
        lago_id: str,
        input_object: Optional[Union[models.VoidInvoiceInput, Mapping[str, Any]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.InvoiceObject:
        """POST /invoices/{lago_id}/void."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/void",
            models.Invoice,
            input_object=input_object,
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def lose_dispute(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """POST /invoices/{lago_id}/lose_dispute."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/lose_dispute",
            models.Invoice,
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def download_pdf(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """POST /invoices/{lago_id}/download_pdf."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/download_pdf",
            models.Invoice,
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def resend_email(
        self,
        lago_id: str,
        input_object: Optional[Union[models.ResendEmailInput, Mapping[str, Any]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> None:
        """POST /invoices/{lago_id}/resend_email."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/resend_email",
            None,
            input_object=input_object,
            timeout=timeout,
            lago_id=lago_id,
        )

    def retry_taxes(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """POST /invoices/{lago_id}/retry_taxes."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/retry_taxes",
            models.Invoice,
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def retry_payment(
        self,
        lago_id: str,
        input_object: Optional[Union[models.RetryInvoicePaymentInput, Mapping[str, Any]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> None:
        """POST /invoices/{lago_id}/retry_payment."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/retry_payment",
            None,
            input_object=input_object,
            timeout=timeout,
            lago_id=lago_id,
        )

    def finalize(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """PUT /invoices/{lago_id}/finalize."""
        return self._request(
            "PUT",
            "/invoices/{lago_id}/finalize",
            models.Invoice,
            result_key="invoice",
            timeout=timeout,
            lago_id=lago_id,
        )

    def refresh(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.InvoiceObject:
        """PUT /invoices/{lago_id}/refresh."""
        return self._request(
            "PUT", "/invoices/{lago_id}/refresh", models.Invoice, result_key="invoice", timeout=timeout, lago_id=lago_id
        )

    def payment_url(
        self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.InvoicePaymentUrlObject:
        """POST /invoices/{lago_id}/payment_url."""
        return self._request(
            "POST",
            "/invoices/{lago_id}/payment_url",
            models.InvoicePaymentUrl,
            result_key="payment_url",
            timeout=timeout,
            lago_id=lago_id,
        )
