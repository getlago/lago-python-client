"""RateCardRate operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class RateCardRateClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /rate_cards/{rate_card_code}/rates."""
        return self._request(
            "GET",
            "/rate_cards/{rate_card_code}/rates",
            models.RateCardRatesCollection,
            options=options,
            timeout=timeout,
        )

    def create(
        self,
        input_object: Union[models.RateCardRateCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardRateObject:
        """POST /rate_cards/{rate_card_code}/rates."""
        return self._request(
            "POST",
            "/rate_cards/{rate_card_code}/rates",
            models.RateCardRate,
            input_object=input_object,
            body_root="rate",
            result_key="rate",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.RateCardRateObject:
        """GET /rate_cards/{rate_card_code}/rates/{code}."""
        return self._request(
            "GET",
            "/rate_cards/{rate_card_code}/rates/{code}",
            models.RateCardRate,
            result_key="rate",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.RateCardRateUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardRateObject:
        """PUT /rate_cards/{rate_card_code}/rates/{code}."""
        return self._request(
            "PUT",
            "/rate_cards/{rate_card_code}/rates/{code}",
            models.RateCardRate,
            input_object=input_object,
            body_root="rate",
            result_key="rate",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.RateCardRateUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardRateObject:
        """PATCH /rate_cards/{rate_card_code}/rates/{code}."""
        return self._request(
            "PATCH",
            "/rate_cards/{rate_card_code}/rates/{code}",
            models.RateCardRate,
            input_object=input_object,
            body_root="rate",
            result_key="rate",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.RateCardRateObject:
        """DELETE /rate_cards/{rate_card_code}/rates/{code}."""
        return self._request(
            "DELETE",
            "/rate_cards/{rate_card_code}/rates/{code}",
            models.RateCardRate,
            result_key="rate",
            timeout=timeout,
            code=code,
        )
