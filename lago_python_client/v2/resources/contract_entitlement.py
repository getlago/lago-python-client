"""ContractEntitlement operations from the pinned OpenAPI v2 specification."""

import warnings
from typing import Any, List, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractEntitlementClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/entitlements."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/entitlements",
            models.ContractEntitlementsCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.EntitlementCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """POST /contracts/{contract_external_id}/entitlements."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/entitlements",
            models.ContractEntitlement,
            input_object=input_object,
            body_root="entitlement",
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractEntitlementObject:
        """GET /contracts/{contract_external_id}/entitlements/{feature_code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/entitlements/{code}",
            models.ContractEntitlement,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{feature_code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/entitlements/{code}",
            models.ContractEntitlement,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update_value(
        self,
        input_object: Union[models.ContractEntitlementValueInput, Mapping[str, Any]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PUT /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("PUT", input_object, code, privilege_code, timeout, options)

    def patch_value(
        self,
        input_object: Union[models.ContractEntitlementValueInput, Mapping[str, Any]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PATCH /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("PATCH", input_object, code, privilege_code, timeout, options)

    def destroy_value(
        self,
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._value_request("DELETE", None, code, privilege_code, timeout, options)

    def destroy_privilege(
        self,
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """Deprecated: use `destroy_value`."""
        warnings.warn("destroy_privilege is deprecated, use destroy_value instead", DeprecationWarning, stacklevel=2)
        return self.destroy_value(code, privilege_code, timeout, options=options)

    def update(
        self,
        input_object: Mapping[str, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> List[models.ContractEntitlementObject]:
        """Deprecated: the API no longer updates several entitlements at once. Use `create` and `patch_value`."""
        warnings.warn(
            "update is deprecated and its route was removed from the API, use create and patch_value instead",
            DeprecationWarning,
            stacklevel=2,
        )
        data = self._request(
            "PATCH",
            "/contracts/{contract_external_id}/entitlements",
            None,
            input_object=input_object,
            body_root="entitlements",
            options=options,
            timeout=timeout,
        )
        items = (data or {}).get("contract_entitlements", (data or {}).get("entitlements", []))
        return [models.ContractEntitlementObject.parse_obj(item) for item in items]

    def _value_request(
        self,
        method: str,
        input_object: Optional[Union[models.ContractEntitlementValueInput, Mapping[str, Any]]],
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout],
        options: Query,
    ) -> models.ContractEntitlementObject:
        return self._request(
            method,
            "/contracts/{contract_external_id}/entitlements/{code}/values/{privilege_code}",
            models.ContractEntitlement,
            input_object=input_object,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            code=code,
            privilege_code=privilege_code,
        )
