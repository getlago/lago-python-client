"""Product operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ProductClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /products."""
        return self._request("GET", "/products", models.ProductsPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.ProductCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductObject:
        """POST /products."""
        return self._request(
            "POST",
            "/products",
            models.Product,
            input_object=input_object,
            body_root="product",
            result_key="product",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ProductObject:
        """GET /products/{code}."""
        return self._request(
            "GET", "/products/{code}", models.Product, result_key="product", options=options, timeout=timeout, code=code
        )

    def update(
        self,
        input_object: Union[models.ProductUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductObject:
        """PUT /products/{code}."""
        return self._request(
            "PUT",
            "/products/{code}",
            models.Product,
            input_object=input_object,
            body_root="product",
            result_key="product",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ProductUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductObject:
        """PATCH /products/{code}."""
        return self._request(
            "PATCH",
            "/products/{code}",
            models.Product,
            input_object=input_object,
            body_root="product",
            result_key="product",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.ProductObject:
        """DELETE /products/{code}."""
        return self._request(
            "DELETE", "/products/{code}", models.Product, result_key="product", timeout=timeout, code=code
        )
