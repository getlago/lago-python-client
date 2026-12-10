from typing import Any, ClassVar, Mapping, Optional, Type

import httpx

from ..base_client import BaseClient
from ..base_model import BaseModel
from ..mixins import DEFAULT_TIMEOUT
from ..models.entitlement import SubscriptionEntitlementResponse
from ..services.json import to_json
from ..services.request import (
    make_headers,
    make_url,
    send_delete_request,
    send_get_request,
    send_patch_request,
)
from ..services.response import (
    Response,
    get_response_data,
    prepare_index_response,
    prepare_object_response,
)


class SubscriptionEntitlementsClient(BaseClient):
    API_RESOURCE: ClassVar[str] = "subscriptions"
    RESPONSE_MODEL: ClassVar[Type[SubscriptionEntitlementResponse]] = SubscriptionEntitlementResponse
    ROOT_NAME: ClassVar[str] = "entitlement"

    def find_all(
        self,
        external_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Mapping[str, Any]:
        """List all entitlements of a subscription (GET /subscriptions/{external_id}/entitlements)."""
        api_response: Response = send_get_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, external_id, "entitlements"),
            ),
            headers=make_headers(api_key=self.api_key),
            timeout=timeout,
            rate_limit_retry_config=self.rate_limit_retry_config,
        )

        return prepare_index_response(
            api_resource="entitlements",
            response_model=self.RESPONSE_MODEL,
            data=get_response_data(response=api_response),
        )

    def find(
        self,
        external_id: str,
        feature_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> SubscriptionEntitlementResponse:
        """Retrieve one entitlement of a subscription (GET /subscriptions/{external_id}/entitlements/{feature_code})."""
        api_response: Response = send_get_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, external_id, "entitlements", feature_code),
            ),
            headers=make_headers(api_key=self.api_key),
            timeout=timeout,
            rate_limit_retry_config=self.rate_limit_retry_config,
        )

        return prepare_object_response(
            response_model=self.RESPONSE_MODEL,
            data=get_response_data(response=api_response, key=self.ROOT_NAME),
        )

    def update(
        self,
        external_id: str,
        input_object: BaseModel,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Mapping[str, Any]:
        """Update entitlements of a subscription (PATCH /subscriptions/{external_id}/entitlements)."""
        api_response: Response = send_patch_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, external_id, "entitlements"),
            ),
            content=to_json(input_object.dict(exclude_none=True)),
            headers=make_headers(api_key=self.api_key),
            timeout=timeout,
            rate_limit_retry_config=self.rate_limit_retry_config,
        )

        return prepare_index_response(
            api_resource="entitlements",
            response_model=self.RESPONSE_MODEL,
            data=get_response_data(response=api_response),
        )

    def destroy(
        self,
        external_id: str,
        feature_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> SubscriptionEntitlementResponse:
        """Remove a feature from a subscription (DELETE /subscriptions/{external_id}/entitlements/{feature_code})."""
        api_response: Response = send_delete_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, external_id, "entitlements", feature_code),
            ),
            headers=make_headers(api_key=self.api_key),
            timeout=timeout,
            rate_limit_retry_config=self.rate_limit_retry_config,
        )

        return prepare_object_response(
            response_model=self.RESPONSE_MODEL,
            data=get_response_data(response=api_response, key=self.ROOT_NAME),
        )
