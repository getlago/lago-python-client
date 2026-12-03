"""ContractWalletAlert operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractWalletAlertClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/wallets/{wallet_code}/alerts."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts",
            models.CatalogWalletAlertsCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.CatalogWalletAlertCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.CatalogWalletAlertObject:
        """POST /contracts/{contract_external_id}/wallets/{wallet_code}/alerts."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts",
            models.CatalogWalletAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            options=options,
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CatalogWalletAlertObject:
        """GET /contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}",
            models.CatalogWalletAlert,
            result_key="alert",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.CatalogWalletAlertUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.CatalogWalletAlertObject:
        """PUT /contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}."""
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}",
            models.CatalogWalletAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            options=options,
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.CatalogWalletAlertUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.CatalogWalletAlertObject:
        """PATCH /contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}",
            models.CatalogWalletAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.CatalogWalletAlertObject:
        """DELETE /contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/alerts/{code}",
            models.CatalogWalletAlert,
            result_key="alert",
            options=options,
            timeout=timeout,
            code=code,
        )
