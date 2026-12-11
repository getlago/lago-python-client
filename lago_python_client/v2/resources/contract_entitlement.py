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
        self, feature_code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractEntitlementObject:
        """GET /contracts/{contract_external_id}/entitlements/{feature_code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/entitlements/{feature_code}",
            models.ContractEntitlement,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
        )

    def destroy(
        self, feature_code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{feature_code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/entitlements/{feature_code}",
            models.ContractEntitlement,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
        )

    def update_value(
        self,
        input_object: Union[models.ContractEntitlementValueInput, Mapping[str, Any]],
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PUT /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}.

        A `None` value removes the plan value for this contract.
        """
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}",
            models.ContractEntitlement,
            input_object=input_object,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )

    def patch_value(
        self,
        input_object: Union[models.ContractEntitlementValueInput, Mapping[str, Any]],
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PATCH /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}",
            models.ContractEntitlement,
            input_object=input_object,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )

    def destroy_value(
        self,
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}.

        Resets the value so that it follows the plan again.
        """
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}",
            models.ContractEntitlement,
            result_key="contract_entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )
