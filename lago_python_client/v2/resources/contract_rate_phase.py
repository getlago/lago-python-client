"""ContractRatePhase operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class ContractRatePhaseClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases."""
        return self._request(
            "GET",
            "/contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases",
            models.ContractRatePhasesCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.RatePhaseCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.RatePhaseObject:
        """POST /contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases."""
        return self._request(
            "POST",
            "/contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases",
            models.ContractRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            options=options,
            timeout=timeout,
        )

    def update(
        self,
        input_object: Union[models.RatePhaseUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.RatePhaseObject:
        """PUT /contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "PUT",
            "/contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.ContractRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            options=options,
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.RatePhaseUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
        *,
        options: Query = None,
    ) -> models.RatePhaseObject:
        """PATCH /contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "PATCH",
            "/contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.ContractRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            options=options,
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT, *, options: Query = None
    ) -> models.RatePhaseObject:
        """DELETE /contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "DELETE",
            "/contracts/{contract_external_id}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.ContractRatePhase,
            result_key="rate_phase",
            options=options,
            timeout=timeout,
            code=code,
        )
