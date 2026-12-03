"""ProductCategory operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ProductCategoryClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /product_categories."""
        return self._request(
            "GET", "/product_categories", models.ProductCategoriesPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.ProductCategoryCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductCategoryObject:
        """POST /product_categories."""
        return self._request(
            "POST",
            "/product_categories",
            models.ProductCategory,
            input_object=input_object,
            body_root="product_category",
            result_key="product_category",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ProductCategoryObject:
        """GET /product_categories/{code}."""
        return self._request(
            "GET",
            "/product_categories/{code}",
            models.ProductCategory,
            result_key="product_category",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.ProductCategoryUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductCategoryObject:
        """PUT /product_categories/{code}."""
        return self._request(
            "PUT",
            "/product_categories/{code}",
            models.ProductCategory,
            input_object=input_object,
            body_root="product_category",
            result_key="product_category",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ProductCategoryUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ProductCategoryObject:
        """PATCH /product_categories/{code}."""
        return self._request(
            "PATCH",
            "/product_categories/{code}",
            models.ProductCategory,
            input_object=input_object,
            body_root="product_category",
            result_key="product_category",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.ProductCategoryObject:
        """DELETE /product_categories/{code}."""
        return self._request(
            "DELETE",
            "/product_categories/{code}",
            models.ProductCategory,
            result_key="product_category",
            timeout=timeout,
            code=code,
        )
