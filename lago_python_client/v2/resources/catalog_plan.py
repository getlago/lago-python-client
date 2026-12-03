"""CatalogPlan operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class CatalogPlanClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /plans."""
        return self._request("GET", "/plans", models.CatalogPlansPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.CatalogPlanCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CatalogPlanObject:
        """POST /plans."""
        return self._request(
            "POST",
            "/plans",
            models.CatalogPlan,
            input_object=input_object,
            body_root="plan",
            result_key="plan",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CatalogPlanObject:
        """GET /plans/{code}."""
        return self._request(
            "GET", "/plans/{code}", models.CatalogPlan, result_key="plan", options=options, timeout=timeout, code=code
        )

    def update(
        self,
        input_object: Union[models.CatalogPlanUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CatalogPlanObject:
        """PUT /plans/{code}."""
        return self._request(
            "PUT",
            "/plans/{code}",
            models.CatalogPlan,
            input_object=input_object,
            body_root="plan",
            result_key="plan",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.CatalogPlanUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CatalogPlanObject:
        """PATCH /plans/{code}."""
        return self._request(
            "PATCH",
            "/plans/{code}",
            models.CatalogPlan,
            input_object=input_object,
            body_root="plan",
            result_key="plan",
            timeout=timeout,
            code=code,
        )
