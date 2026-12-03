"""Customer operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class CustomerClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /customers."""
        return self._request("GET", "/customers", models.CustomersPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.CustomerCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CustomerEndpointObject:
        """POST /customers."""
        return self._request(
            "POST",
            "/customers",
            models.Customer,
            input_object=input_object,
            body_root="customer",
            result_key="customer",
            timeout=timeout,
        )

    def find(
        self, external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CustomerEndpointObject:
        """GET /customers/{external_id}."""
        return self._request(
            "GET",
            "/customers/{external_id}",
            models.Customer,
            result_key="customer",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def update(
        self,
        input_object: Union[models.CustomerUpdate, Mapping[str, Any]],
        external_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CustomerEndpointObject:
        """PUT /customers/{external_id}."""
        return self._request(
            "PUT",
            "/customers/{external_id}",
            models.Customer,
            input_object=input_object,
            body_root="customer",
            result_key="customer",
            timeout=timeout,
            external_id=external_id,
        )

    def patch(
        self,
        input_object: Union[models.CustomerUpdate, Mapping[str, Any]],
        external_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CustomerEndpointObject:
        """PATCH /customers/{external_id}."""
        return self._request(
            "PATCH",
            "/customers/{external_id}",
            models.Customer,
            input_object=input_object,
            body_root="customer",
            result_key="customer",
            timeout=timeout,
            external_id=external_id,
        )

    def destroy(
        self, external_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CustomerEndpointObject:
        """DELETE /customers/{external_id}."""
        return self._request(
            "DELETE",
            "/customers/{external_id}",
            models.Customer,
            result_key="customer",
            timeout=timeout,
            external_id=external_id,
        )

    def checkout_url(
        self, customer_external_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CheckoutUrlObject:
        """POST /customers/{customer_external_id}/checkout_url."""
        return self._request(
            "POST",
            "/customers/{customer_external_id}/checkout_url",
            models.CheckoutUrl,
            result_key="checkout_url",
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def invoices(
        self, customer_external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Mapping[str, Any]:
        """GET /customers/{customer_external_id}/invoices."""
        return self._request(
            "GET",
            "/customers/{customer_external_id}/invoices",
            models.InvoicesPaginated,
            options=options,
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def credit_notes(
        self, customer_external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Mapping[str, Any]:
        """GET /customers/{customer_external_id}/credit_notes."""
        return self._request(
            "GET",
            "/customers/{customer_external_id}/credit_notes",
            models.CreditNotesPaginated,
            options=options,
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def payments(
        self, customer_external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Mapping[str, Any]:
        """GET /customers/{customer_external_id}/payments."""
        return self._request(
            "GET",
            "/customers/{customer_external_id}/payments",
            models.PaymentsPaginated,
            options=options,
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def payment_requests(
        self, customer_external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Mapping[str, Any]:
        """GET /customers/{customer_external_id}/payment_requests."""
        return self._request(
            "GET",
            "/customers/{customer_external_id}/payment_requests",
            models.PaymentRequestsPaginated,
            options=options,
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def payment_methods(
        self, customer_external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Mapping[str, Any]:
        """GET /customers/{customer_external_id}/payment_methods."""
        return self._request(
            "GET",
            "/customers/{customer_external_id}/payment_methods",
            models.PaymentMethodsPaginated,
            options=options,
            timeout=timeout,
            customer_external_id=customer_external_id,
        )

    def destroy_payment_method(
        self, customer_external_id: str, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PaymentMethodObject:
        """DELETE /customers/{customer_external_id}/payment_methods/{lago_id}."""
        return self._request(
            "DELETE",
            "/customers/{customer_external_id}/payment_methods/{lago_id}",
            models.PaymentMethod,
            result_key="payment_method",
            timeout=timeout,
            customer_external_id=customer_external_id,
            lago_id=lago_id,
        )

    def set_default_payment_method(
        self, customer_external_id: str, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PaymentMethodObject:
        """PUT /customers/{customer_external_id}/payment_methods/{lago_id}/set_as_default."""
        return self._request(
            "PUT",
            "/customers/{customer_external_id}/payment_methods/{lago_id}/set_as_default",
            models.PaymentMethod,
            result_key="payment_method",
            timeout=timeout,
            customer_external_id=customer_external_id,
            lago_id=lago_id,
        )
