"""ContractAlert operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractAlertClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/alerts."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/alerts",
            models.ContractAlertsPaginated,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.ContractAlertCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ContractAlertObject:
        """POST /contracts/{contract_external_id}/alerts."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/alerts",
            models.ContractAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractAlertObject:
        """GET /contracts/{contract_external_id}/alerts/{code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/alerts/{code}",
            models.ContractAlert,
            result_key="alert",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.ContractAlertUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ContractAlertObject:
        """PUT /contracts/{contract_external_id}/alerts/{code}."""
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/alerts/{code}",
            models.ContractAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ContractAlertUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.ContractAlertObject:
        """PATCH /contracts/{contract_external_id}/alerts/{code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/alerts/{code}",
            models.ContractAlert,
            input_object=input_object,
            body_root="alert",
            result_key="alert",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.ContractAlertObject:
        """DELETE /contracts/{contract_external_id}/alerts/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/alerts/{code}",
            models.ContractAlert,
            result_key="alert",
            timeout=timeout,
            code=code,
        )
