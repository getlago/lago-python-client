"""ContractWalletTransaction operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractWalletTransactionClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/wallets/{wallet_code}/transactions."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/transactions",
            models.ContractWalletTransactionsPaginated,
            options=options,
            timeout=timeout,
        )

    def find(
        self, id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractWalletTransactionObject:
        """GET /contracts/{contract_external_id}/wallets/{wallet_code}/transactions/{id}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/wallets/{wallet_code}/transactions/{id}",
            models.ContractWalletTransaction,
            result_key="wallet_transaction",
            options=options,
            timeout=timeout,
            id=id,
        )
