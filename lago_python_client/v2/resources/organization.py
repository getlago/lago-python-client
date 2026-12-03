"""Organization operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class OrganizationClient(BaseClient):
    def find(
        self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.OrganizationObject:
        """GET /organizations."""
        return self._request(
            "GET", "/organizations", models.Organization, result_key="organization", options=options, timeout=timeout
        )

    def update(
        self,
        input_object: Union[models.OrganizationUpdate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.OrganizationObject:
        """PUT /organizations."""
        return self._request(
            "PUT",
            "/organizations",
            models.Organization,
            input_object=input_object,
            body_root="organization",
            result_key="organization",
            timeout=timeout,
        )
