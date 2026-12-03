"""Tax operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class TaxClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /taxes."""
        return self._request("GET", "/taxes", models.TaxesPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.TaxCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.TaxObject:
        """POST /taxes."""
        return self._request(
            "POST", "/taxes", models.Tax, input_object=input_object, body_root="tax", result_key="tax", timeout=timeout
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.TaxObject:
        """GET /taxes/{code}."""
        return self._request(
            "GET", "/taxes/{code}", models.Tax, result_key="tax", options=options, timeout=timeout, code=code
        )

    def update(
        self,
        input_object: Union[models.TaxUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.TaxObject:
        """PUT /taxes/{code}."""
        return self._request(
            "PUT",
            "/taxes/{code}",
            models.Tax,
            input_object=input_object,
            body_root="tax",
            result_key="tax",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.TaxUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.TaxObject:
        """PATCH /taxes/{code}."""
        return self._request(
            "PATCH",
            "/taxes/{code}",
            models.Tax,
            input_object=input_object,
            body_root="tax",
            result_key="tax",
            timeout=timeout,
            code=code,
        )

    def destroy(self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.TaxObject:
        """DELETE /taxes/{code}."""
        return self._request("DELETE", "/taxes/{code}", models.Tax, result_key="tax", timeout=timeout, code=code)
