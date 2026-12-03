"""ContractWallet operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractWalletClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/wallets."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets",
            models.ContractWalletsPaginated,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.ContractWalletCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractWalletObject:
        """POST /contracts/{contract_external_id}/wallets."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/wallets",
            models.ContractWallet,
            input_object=input_object,
            body_root="contract_wallet",
            result_key="contract_wallet",
            options=options,
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractWalletObject:
        """GET /contracts/{contract_external_id}/wallets/{code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets/{code}",
            models.ContractWallet,
            result_key="contract_wallet",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.ContractWalletUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractWalletObject:
        """PUT /contracts/{contract_external_id}/wallets/{code}."""
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/wallets/{code}",
            models.ContractWallet,
            input_object=input_object,
            body_root="contract_wallet",
            result_key="contract_wallet",
            options=options,
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ContractWalletUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractWalletObject:
        """PATCH /contracts/{contract_external_id}/wallets/{code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/wallets/{code}",
            models.ContractWallet,
            input_object=input_object,
            body_root="contract_wallet",
            result_key="contract_wallet",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractWalletObject:
        """DELETE /contracts/{contract_external_id}/wallets/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/wallets/{code}",
            models.ContractWallet,
            result_key="contract_wallet",
            options=options,
            timeout=timeout,
            code=code,
        )
