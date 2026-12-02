"""BillableMetric operations from the pinned OpenAPI v2 specification."""

from typing import Any, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class BillableMetricClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /billable_metrics."""
        return self._request(
            "GET", "/billable_metrics", models.BillableMetricsPaginated, options=options, timeout=timeout
        )

    def create(
        self,
        input_object: Union[models.BillableMetricCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillableMetricEndpointObject:
        """POST /billable_metrics."""
        return self._request(
            "POST",
            "/billable_metrics",
            models.BillableMetric,
            input_object=input_object,
            body_root="billable_metric",
            result_key="billable_metric",
            timeout=timeout,
        )

    def find(
        self, code: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.BillableMetricEndpointObject:
        """GET /billable_metrics/{code}."""
        return self._request(
            "GET",
            "/billable_metrics/{code}",
            models.BillableMetric,
            result_key="billable_metric",
            options=options,
            timeout=timeout,
            code=code,
        )

    def update(
        self,
        input_object: Union[models.BillableMetricUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillableMetricEndpointObject:
        """PUT /billable_metrics/{code}."""
        return self._request(
            "PUT",
            "/billable_metrics/{code}",
            models.BillableMetric,
            input_object=input_object,
            body_root="billable_metric",
            result_key="billable_metric",
            timeout=timeout,
            code=code,
        )

    def patch(
        self,
        input_object: Union[models.BillableMetricUpdate, Mapping[str, Any]],
        code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.BillableMetricEndpointObject:
        """PATCH /billable_metrics/{code}."""
        return self._request(
            "PATCH",
            "/billable_metrics/{code}",
            models.BillableMetric,
            input_object=input_object,
            body_root="billable_metric",
            result_key="billable_metric",
            timeout=timeout,
            code=code,
        )

    def destroy(
        self, code: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.BillableMetricEndpointObject:
        """DELETE /billable_metrics/{code}."""
        return self._request(
            "DELETE",
            "/billable_metrics/{code}",
            models.BillableMetric,
            result_key="billable_metric",
            timeout=timeout,
            code=code,
        )
