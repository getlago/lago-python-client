"""FeaturePrivilege operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class FeaturePrivilegeClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /features/{feature_code}/privileges."""
        return self._request(
            "GET",
            "/features/{feature_code}/privileges",
            models.FeaturePrivilegesCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.FeaturePrivilegeCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeaturePrivilegeObject:
        """POST /features/{feature_code}/privileges."""
        return self._request(
            "POST",
            "/features/{feature_code}/privileges",
            models.FeaturePrivilege,
            input_object=input_object,
            body_root="privilege",
            result_key="privilege",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.FeaturePrivilegeObject:
        """GET /features/{feature_code}/privileges/{code}."""
        return self._request(
            "GET",
            "/features/{feature_code}/privileges/{code}",
            models.FeaturePrivilege,
            result_key="privilege",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.FeaturePrivilegeUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeaturePrivilegeObject:
        """PUT /features/{feature_code}/privileges/{code}."""
        return self._request(
            "PUT",
            "/features/{feature_code}/privileges/{code}",
            models.FeaturePrivilege,
            input_object=input_object,
            body_root="privilege",
            result_key="privilege",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.FeaturePrivilegeUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.FeaturePrivilegeObject:
        """PATCH /features/{feature_code}/privileges/{code}."""
        return self._request(
            "PATCH",
            "/features/{feature_code}/privileges/{code}",
            models.FeaturePrivilege,
            input_object=input_object,
            body_root="privilege",
            result_key="privilege",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.FeaturePrivilegeObject:
        """DELETE /features/{feature_code}/privileges/{code}."""
        return self._request(
            "DELETE",
            "/features/{feature_code}/privileges/{code}",
            models.FeaturePrivilege,
            result_key="privilege",
            timeout=timeout,
            code=code,
        )
