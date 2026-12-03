"""Contract operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts."""
        return self._request("GET", "/contracts", models.ContractsPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.ContractCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ContractObject:
        """POST /contracts."""
        return self._request(
            "POST",
            "/contracts",
            models.Contract,
            input_object=input_object,
            body_root="contract",
            result_key="contract",
            timeout=timeout,
        )

    def find(
        self, external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractObject:
        """GET /contracts/{external_id}."""
        return self._request(
            "GET",
            "/contracts/{external_id}",
            models.Contract,
            result_key="contract",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def update(
        self,
        input_object: Union[models.ContractUpdate, Mapping[str, Any]],
        external_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractObject:
        """PUT /contracts/{external_id}."""
        return self._request(
            "PUT",
            "/contracts/{external_id}",
            models.Contract,
            input_object=input_object,
            body_root="contract",
            result_key="contract",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def patch(
        self,
        input_object: Union[models.ContractUpdate, Mapping[str, Any]],
        external_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractObject:
        """PATCH /contracts/{external_id}."""
        return self._request(
            "PATCH",
            "/contracts/{external_id}",
            models.Contract,
            input_object=input_object,
            body_root="contract",
            result_key="contract",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def destroy(
        self, external_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractObject:
        """DELETE /contracts/{external_id}."""
        return self._request(
            "DELETE",
            "/contracts/{external_id}",
            models.Contract,
            result_key="contract",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def publish(
        self, external_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractObject:
        """POST /contracts/{external_id}/publish."""
        return self._request(
            "POST",
            "/contracts/{external_id}/publish",
            models.Contract,
            result_key="contract",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )

    def current_usage(
        self, external_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractUsageObject:
        """GET /contracts/{external_id}/current_usage."""
        return self._request(
            "GET",
            "/contracts/{external_id}/current_usage",
            models.ContractUsage,
            result_key="current_usage",
            options=options,
            timeout=timeout,
            external_id=external_id,
        )
