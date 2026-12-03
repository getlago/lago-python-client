"""PlanAppliedRateCard operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class PlanAppliedRateCardClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /plans/{plan_code}/applied_rate_cards."""
        return self._request(
            "GET",
            "/plans/{plan_code}/applied_rate_cards",
            models.PlanAppliedRateCardsPaginated,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.PlanAppliedRateCardCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanAppliedRateCardObject:
        """POST /plans/{plan_code}/applied_rate_cards."""
        return self._request(
            "POST",
            "/plans/{plan_code}/applied_rate_cards",
            models.PlanAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanAppliedRateCardObject:
        """GET /plans/{plan_code}/applied_rate_cards/{code}."""
        return self._request(
            "GET",
            "/plans/{plan_code}/applied_rate_cards/{code}",
            models.PlanAppliedRateCard,
            result_key="applied_rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.PlanAppliedRateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanAppliedRateCardObject:
        """PUT /plans/{plan_code}/applied_rate_cards/{code}."""
        return self._request(
            "PUT",
            "/plans/{plan_code}/applied_rate_cards/{code}",
            models.PlanAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.PlanAppliedRateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.PlanAppliedRateCardObject:
        """PATCH /plans/{plan_code}/applied_rate_cards/{code}."""
        return self._request(
            "PATCH",
            "/plans/{plan_code}/applied_rate_cards/{code}",
            models.PlanAppliedRateCard,
            input_object=input_object,
            body_root="applied_rate_card",
            result_key="applied_rate_card",
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.PlanAppliedRateCardObject:
        """DELETE /plans/{plan_code}/applied_rate_cards/{code}."""
        return self._request(
            "DELETE",
            "/plans/{plan_code}/applied_rate_cards/{code}",
            models.PlanAppliedRateCard,
            result_key="applied_rate_card",
            timeout=timeout,
            code=code,
        )
