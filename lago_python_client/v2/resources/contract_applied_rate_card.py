"""ContractAppliedRateCard operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractAppliedRateCardClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/applied_rate_cards."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/applied_rate_cards",
            models.ContractAppliedRateCardsPaginated,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.ContractAppliedRateCardCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractAppliedRateCardObject:
        """POST /contracts/{contract_external_id}/applied_rate_cards."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/applied_rate_cards",
            models.ContractAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.ContractAppliedRateCardObject:
        """GET /contracts/{contract_external_id}/applied_rate_cards/{code}."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/applied_rate_cards/{code}",
            models.ContractAppliedRateCard,
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.ContractAppliedRateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractAppliedRateCardObject:
        """PUT /contracts/{contract_external_id}/applied_rate_cards/{code}."""
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/applied_rate_cards/{code}",
            models.ContractAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.ContractAppliedRateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.ContractAppliedRateCardObject:
        """PATCH /contracts/{contract_external_id}/applied_rate_cards/{code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/applied_rate_cards/{code}",
            models.ContractAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.ContractAppliedRateCardObject:
        """DELETE /contracts/{contract_external_id}/applied_rate_cards/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/applied_rate_cards/{code}",
            models.ContractAppliedRateCard,
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )
