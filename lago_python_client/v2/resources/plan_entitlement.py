"""PlanEntitlement operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PlanEntitlementClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /plans/{plan_code}/entitlements."""
        return self._request(
            "GET",
            "/plans/{plan_code}/entitlements",
            models.PlanEntitlementsCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.EntitlementCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """POST /plans/{plan_code}/entitlements."""
        return self._request(
            "POST",
            "/plans/{plan_code}/entitlements",
            models.PlanEntitlement,
            input_object=input_object,
            body_root="entitlement",
            result_key="plan_entitlement",
            timeout=timeout,
        )

    def find(
        self, feature_code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """GET /plans/{plan_code}/entitlements/{feature_code}."""
        return self._request(
            "GET",
            "/plans/{plan_code}/entitlements/{feature_code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
        )

    def destroy(
        self, feature_code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """DELETE /plans/{plan_code}/entitlements/{feature_code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/entitlements/{feature_code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            timeout=timeout,
            feature_code=feature_code,
        )

    def update_value(
        self,
        input_object: Union[models.PlanEntitlementValueInput, Mapping[str, Any]],
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """PUT /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._request(
            "PUT",
            "/plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}",
            models.PlanEntitlement,
            input_object=input_object,
            result_key="plan_entitlement",
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )

    def patch_value(
        self,
        input_object: Union[models.PlanEntitlementValueInput, Mapping[str, Any]],
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """PATCH /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._request(
            "PATCH",
            "/plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}",
            models.PlanEntitlement,
            input_object=input_object,
            result_key="plan_entitlement",
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )

    def destroy_value(
        self,
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """DELETE /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )
