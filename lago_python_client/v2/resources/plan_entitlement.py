"""PlanEntitlement operations from the pinned OpenAPI v2 specification."""

from typing import Any, List, Mapping, Optional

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

    def replace(
        self, input_object: Mapping[str, Mapping[str, Any]], timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> List[models.PlanEntitlementObject]:
        """POST /plans/{plan_code}/entitlements."""
        return self._request(
            "POST",
            "/plans/{plan_code}/entitlements",
            models.PlanEntitlementsCollection,
            input_object=input_object,
            body_root="entitlements",
            result_key="plan_entitlements",
            timeout=timeout,
        )

    def update(
        self, input_object: Mapping[str, Mapping[str, Any]], timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> List[models.PlanEntitlementObject]:
        """PATCH /plans/{plan_code}/entitlements."""
        return self._request(
            "PATCH",
            "/plans/{plan_code}/entitlements",
            models.PlanEntitlementsCollection,
            input_object=input_object,
            body_root="entitlements",
            result_key="plan_entitlements",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """GET /plans/{plan_code}/entitlements/{code}."""
        return self._request(
            "GET",
            "/plans/{plan_code}/entitlements/{code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.PlanEntitlementObject:
        """DELETE /plans/{plan_code}/entitlements/{code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/entitlements/{code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            timeout=timeout,
            code=code,
        )

    def destroy_privilege(
        self, code: str, privilege_code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """DELETE /plans/{plan_code}/entitlements/{code}/privileges/{privilege_code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/entitlements/{code}/privileges/{privilege_code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            timeout=timeout,
            code=code,
            privilege_code=privilege_code,
        )
