"""Feature operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class FeatureClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /features."""
        return self._request("GET", "/features", models.FeaturesPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.FeatureCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.FeatureObject:
        """POST /features."""
        return self._request(
            "POST",
            "/features",
            models.Feature,
            input_object=input_object,
            body_root="feature",
            result_key="feature",
            options=options,
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.FeatureObject:
        """GET /features/{code}."""
        return self._request(
            "GET", "/features/{code}", models.Feature, result_key="feature", options=options, timeout=timeout, code=code
        )

    def update(
        self,
        input_object: Union[models.FeatureUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeatureObject:
        """PUT /features/{code}."""
        return self._request(
            "PUT",
            "/features/{code}",
            models.Feature,
            input_object=input_object,
            body_root="feature",
            result_key="feature",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.FeatureUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeatureObject:
        """PATCH /features/{code}."""
        return self._request(
            "PATCH",
            "/features/{code}",
            models.Feature,
            input_object=input_object,
            body_root="feature",
            result_key="feature",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.FeatureObject:
        """DELETE /features/{code}."""
        return self._request(
            "DELETE", "/features/{code}", models.Feature, result_key="feature", timeout=timeout, code=code
        )
