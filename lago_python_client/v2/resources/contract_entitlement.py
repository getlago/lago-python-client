"""ContractEntitlement operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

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
