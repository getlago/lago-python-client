"""PlanRatePhase operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PlanRatePhaseClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases."""
        return self._request(
            "GET",
            "/plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases",
            models.PlanRatePhasesCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.RatePhaseCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RatePhaseObject:
        """POST /plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases."""
        return self._request(
            "POST",
            "/plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases",
            models.PlanRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            timeout=timeout,
        )

    def update(
        self,
        input_object: Union[models.RatePhaseUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RatePhaseObject:
        """PUT /plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "PUT",
            "/plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.PlanRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.RatePhaseUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RatePhaseObject:
        """PATCH /plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "PATCH",
            "/plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.PlanRatePhase,
            input_object=input_object,
            body_root="rate_phase",
            result_key="rate_phase",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.RatePhaseObject:
        """DELETE /plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/applied_rate_cards/{applied_rate_card_code}/rate_phases/{code}",
            models.PlanRatePhase,
            result_key="rate_phase",
            timeout=timeout,
            code=code,
        )
