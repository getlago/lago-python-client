"""ContractEntitlement operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Input, Query

PATH = "/contracts/{contract_external_id}/entitlements"
ENTITLEMENT_PATH = PATH + "/{feature_code}"
VALUE_PATH = ENTITLEMENT_PATH + "/values/{privilege_code}"


class ContractEntitlementClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/entitlements."""
        return self._request("GET", PATH, models.ContractEntitlementsCollection, options=options, timeout=timeout)

    def create(
        self, input_object: Input, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractEntitlementObject:
        """POST /contracts/{contract_external_id}/entitlements."""
        return self._request(
            "POST",
            PATH,
            models.ContractEntitlement,
            input_object=input_object,
            body_root="entitlement",
            result_key="entitlement",
            options=options,
            timeout=timeout,
        )

    def find(
        self, feature_code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractEntitlementObject:
        """GET /contracts/{contract_external_id}/entitlements/{feature_code}."""
        return self._request(
            "GET",
            ENTITLEMENT_PATH,
            models.ContractEntitlement,
            result_key="entitlement",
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
            ENTITLEMENT_PATH,
            models.ContractEntitlement,
            result_key="entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
        )

    def update_value(
        self,
        input_object: Input,
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PUT /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}.

        A `None` value removes the plan value for this contract.
        """
        return self._set_value("PUT", input_object, feature_code, privilege_code, timeout, options)

    def patch_value(
        self,
        input_object: Input,
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """PATCH /contracts/{contract_external_id}/entitlements/{feature_code}/values/{privilege_code}."""
        return self._set_value("PATCH", input_object, feature_code, privilege_code, timeout, options)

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
            VALUE_PATH,
            models.ContractEntitlement,
            result_key="entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )

    def _set_value(
        self,
        method: str,
        input_object: Input,
        feature_code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout],
        options: Query,
    ) -> models.ContractEntitlementObject:
        return self._request(
            method,
            VALUE_PATH,
            models.ContractEntitlement,
            input_object=input_object,
            result_key="entitlement",
            options=options,
            timeout=timeout,
            feature_code=feature_code,
            privilege_code=privilege_code,
        )
