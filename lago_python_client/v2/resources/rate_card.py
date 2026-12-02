"""RateCard operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class RateCardClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /rate_cards."""
        return self._request("GET", "/rate_cards", models.RateCardsPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.RateCardCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardObject:
        """POST /rate_cards."""
        return self._request(
            "POST",
            "/rate_cards",
            models.RateCard,
            input_object=input_object,
            body_root="rate_card",
            result_key="rate_card",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.RateCardObject:
        """GET /rate_cards/{code}."""
        return self._request(
            "GET",
            "/rate_cards/{code}",
            models.RateCard,
            result_key="rate_card",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.RateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardObject:
        """PUT /rate_cards/{code}."""
        return self._request(
            "PUT",
            "/rate_cards/{code}",
            models.RateCard,
            input_object=input_object,
            body_root="rate_card",
            result_key="rate_card",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.RateCardUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.RateCardObject:
        """PATCH /rate_cards/{code}."""
        return self._request(
            "PATCH",
            "/rate_cards/{code}",
            models.RateCard,
            input_object=input_object,
            body_root="rate_card",
            result_key="rate_card",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.RateCardObject:
        """DELETE /rate_cards/{code}."""
        return self._request(
            "DELETE", "/rate_cards/{code}", models.RateCard, result_key="rate_card", timeout=timeout, code=code
        )
