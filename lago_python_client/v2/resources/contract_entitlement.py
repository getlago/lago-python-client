"""ContractEntitlement operations from the pinned OpenAPI v2 specification."""

from typing import Any, List, Mapping, Optional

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

    def update(
        self,
        input_object: Mapping[str, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> List[models.ContractEntitlementObject]:
        """PATCH /contracts/{contract_external_id}/entitlements."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/entitlements",
            models.ContractEntitlementsCollection,
            input_object=input_object,
            body_root="entitlements",
            result_key="entitlements",
            options=options,
            timeout=timeout,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/entitlements/{code}",
            models.ContractEntitlement,
            result_key="entitlement",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy_privilege(
        self,
        code: str,
        privilege_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractEntitlementObject:
        """DELETE /contracts/{contract_external_id}/entitlements/{code}/privileges/{privilege_code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/entitlements/{code}/privileges/{privilege_code}",
            models.ContractEntitlement,
            result_key="entitlement",
            options=options,
            timeout=timeout,
            code=code,
            privilege_code=privilege_code,
        )
