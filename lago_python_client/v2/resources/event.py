"""Event operations from the pinned OpenAPI v2 specification."""

from typing import Any, List, Mapping, Optional, Sequence, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class EventClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /events."""
        return self._request("GET", "/events", models.EventsPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.EventCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.EventObject:
        """POST /events."""
        return self._request(
            "POST",
            "/events",
            models.Event,
            input_object=input_object,
            body_root="event",
            result_key="event",
            timeout=timeout,
        )

    def create_batch(
        self,
        input_object: Sequence[Union[models.EventInput, Mapping[str, Any]]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> List[models.EventObject]:
        """POST /events/batch."""
        return self._request(
            "POST",
            "/events/batch",
            models.EventsCollection,
            input_object=input_object,
            body_root="events",
            result_key="events",
            timeout=timeout,
        )
