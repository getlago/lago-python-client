"""ProductFilter operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ProductFilterClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /products/{product_code}/filters."""
        return self._request(
            "GET", "/products/{product_code}/filters", models.ProductFiltersPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.ProductFilterCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductFilterObject:
        """POST /products/{product_code}/filters."""
        return self._request(
            "POST",
            "/products/{product_code}/filters",
            models.ProductFilter,
            input_object=input_object,
            body_root="filter",
            result_key="filter",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ProductFilterObject:
        """GET /products/{product_code}/filters/{code}."""
        return self._request(
            "GET",
            "/products/{product_code}/filters/{code}",
            models.ProductFilter,
            result_key="filter",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.ProductFilterUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductFilterObject:
        """PUT /products/{product_code}/filters/{code}."""
        return self._request(
            "PUT",
            "/products/{product_code}/filters/{code}",
            models.ProductFilter,
            input_object=input_object,
            body_root="filter",
            result_key="filter",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ProductFilterUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductFilterObject:
        """PATCH /products/{product_code}/filters/{code}."""
        return self._request(
            "PATCH",
            "/products/{product_code}/filters/{code}",
            models.ProductFilter,
            input_object=input_object,
            body_root="filter",
            result_key="filter",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.ProductFilterObject:
        """DELETE /products/{product_code}/filters/{code}."""
        return self._request(
            "DELETE",
            "/products/{product_code}/filters/{code}",
            models.ProductFilter,
            result_key="filter",
            timeout=timeout,
            code=code,
        )
