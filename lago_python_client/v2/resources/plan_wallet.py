"""PlanWallet operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PlanWalletClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /plans/{plan_code}/wallets."""
        return self._request(
            "GET", "/plans/{plan_code}/wallets", models.PlanWalletsPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.PlanWalletCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanWalletObject:
        """POST /plans/{plan_code}/wallets."""
        return self._request(
            "POST",
            "/plans/{plan_code}/wallets",
            models.PlanWallet,
            input_object=input_object,
            body_root="plan_wallet",
            result_key="plan_wallet",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanWalletObject:
        """GET /plans/{plan_code}/wallets/{code}."""
        return self._request(
            "GET",
            "/plans/{plan_code}/wallets/{code}",
            models.PlanWallet,
            result_key="plan_wallet",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.PlanWalletUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanWalletObject:
        """PUT /plans/{plan_code}/wallets/{code}."""
        return self._request(
            "PUT",
            "/plans/{plan_code}/wallets/{code}",
            models.PlanWallet,
            input_object=input_object,
            body_root="plan_wallet",
            result_key="plan_wallet",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.PlanWalletUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanWalletObject:
        """PATCH /plans/{plan_code}/wallets/{code}."""
        return self._request(
            "PATCH",
            "/plans/{plan_code}/wallets/{code}",
            models.PlanWallet,
            input_object=input_object,
            body_root="plan_wallet",
            result_key="plan_wallet",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.PlanWalletObject:
        """DELETE /plans/{plan_code}/wallets/{code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/wallets/{code}",
            models.PlanWallet,
            result_key="plan_wallet",
            timeout=timeout,
            code=code,
        )
