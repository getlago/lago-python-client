from typing import Any, ClassVar, Mapping, Optional, Type

import httpx

from ..base_client import BaseClient
from ..base_model import BaseModel
from ..mixins import DEFAULT_TIMEOUT
from ..models.entitlement import PlanEntitlementResponse
from ..services.json import to_json
from ..services.request import (
    make_headers,
    make_url,
    send_delete_request,
    send_get_request,
    send_patch_request,
    send_post_request,
)
from ..services.response import (
    Response,
    get_response_data,
    prepare_index_response,
    prepare_object_response,
)


class PlanEntitlementsClient(BaseClient):
    API_RESOURCE: ClassVar[str] = "plans"
    RESPONSE_MODEL: ClassVar[Type[PlanEntitlementResponse]] = PlanEntitlementResponse
    ROOT_NAME: ClassVar[str] = "entitlement"

    def create(
        self,
        plan_code: str,
        input_object: BaseModel,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Mapping[str, Any]:
        """Replace all entitlements of a plan (POST /plans/{code}/entitlements)."""
        api_response: Response = send_post_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, plan_code, "entitlements"),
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

    def find_all(
        self,
        plan_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Mapping[str, Any]:
        """List all entitlements of a plan (GET /plans/{code}/entitlements)."""
        api_response: Response = send_get_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, plan_code, "entitlements"),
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
        plan_code: str,
        feature_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> PlanEntitlementResponse:
        """Retrieve one entitlement of a plan (GET /plans/{code}/entitlements/{feature_code})."""
        api_response: Response = send_get_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, plan_code, "entitlements", feature_code),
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
        plan_code: str,
        input_object: BaseModel,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Mapping[str, Any]:
        """Partially update entitlements of a plan (PATCH /plans/{code}/entitlements)."""
        api_response: Response = send_patch_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, plan_code, "entitlements"),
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
        plan_code: str,
        feature_code: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> PlanEntitlementResponse:
        """Remove a feature from a plan (DELETE /plans/{code}/entitlements/{feature_code})."""
        api_response: Response = send_delete_request(
            url=make_url(
                origin=self.base_url,
                path_parts=(self.API_RESOURCE, plan_code, "entitlements", feature_code),
            ),
            headers=make_headers(api_key=self.api_key),
            timeout=timeout,
            rate_limit_retry_config=self.rate_limit_retry_config,
        )

        return prepare_object_response(
            response_model=self.RESPONSE_MODEL,
            data=get_response_data(response=api_response, key=self.ROOT_NAME),
        )
