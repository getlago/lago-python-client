"""PlanEntitlement operations from the pinned OpenAPI v2 specification."""

import warnings
from typing import Any, List, Mapping, Optional, Union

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
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """GET /plans/{plan_code}/entitlements/{feature_code}."""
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
        """DELETE /plans/{plan_code}/entitlements/{feature_code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/entitlements/{code}",
            models.PlanEntitlement,
            result_key="plan_entitlement",
            timeout=timeout,
            code=code,
        )

    def update_value(
        self,
        input_object: Union[models.PlanEntitlementValueInput, Mapping[str, Any]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """PUT /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("PUT", input_object, code, privilege_code, timeout)

    def patch_value(
        self,
        input_object: Union[models.PlanEntitlementValueInput, Mapping[str, Any]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanEntitlementObject:
        """PATCH /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("PATCH", input_object, code, privilege_code, timeout)

    def destroy_value(
        self, code: str, privilege_code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """DELETE /plans/{plan_code}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("DELETE", None, code, privilege_code, timeout)

    def destroy_privilege(
        self, code: str, privilege_code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanEntitlementObject:
        """Deprecated: use `destroy_value`."""
        warnings.warn("destroy_privilege is deprecated, use destroy_value instead", DeprecationWarning, stacklevel=2)
        return self.destroy_value(code, privilege_code, timeout)

    def replace(
        self, input_object: Mapping[str, Mapping[str, Any]], timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> List[models.PlanEntitlementObject]:
        """Deprecated: the API no longer replaces all entitlements at once. Use `create`, `update_value` and `destroy`."""
        warnings.warn(
            "replace is deprecated and its route was removed from the API, use create, update_value and destroy instead",
            DeprecationWarning,
            stacklevel=2,
        )
        return self._legacy_bulk_request("POST", input_object, timeout)

    def update(
        self, input_object: Mapping[str, Mapping[str, Any]], timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> List[models.PlanEntitlementObject]:
        """Deprecated: the API no longer updates several entitlements at once. Use `create` and `patch_value`."""
        warnings.warn(
            "update is deprecated and its route was removed from the API, use create and patch_value instead",
            DeprecationWarning,
            stacklevel=2,
        )
        return self._legacy_bulk_request("PATCH", input_object, timeout)

    def _value_request(
        self,
        method: str,
        input_object: Optional[Union[models.PlanEntitlementValueInput, Mapping[str, Any]]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout],
    ) -> models.PlanEntitlementObject:
        return self._request(
            method,
            "/plans/{plan_code}/entitlements/{code}/values/{privilege_code}",
            models.PlanEntitlement,
            input_object=input_object,
            result_key="plan_entitlement",
            timeout=timeout,
            code=code,
            privilege_code=privilege_code,
        )

    def _legacy_bulk_request(
        self, method: str, input_object: Mapping[str, Mapping[str, Any]], timeout: Optional[httpx.Timeout]
    ) -> List[Any]:
        data = self._request(
            method,
            "/plans/{plan_code}/entitlements",
            None,
            input_object=input_object,
            body_root="entitlements",
            timeout=timeout,
        )
        items = (data or {}).get("plan_entitlements", [])
        return [models.PlanEntitlementObject.parse_obj(item) for item in items]
