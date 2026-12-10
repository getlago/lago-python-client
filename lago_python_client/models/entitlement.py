from typing import Any, Dict, List, Optional

from lago_python_client.base_model import BaseModel

from ..base_model import BaseResponseModel


class Entitlement(BaseModel):
    """Feature entitlement payload: feature code -> privilege values."""

    feature_code: str
    values: Optional[Dict[str, Any]]


class Entitlements(BaseModel):
    __root__: Dict[str, Optional[Dict[str, Any]]]


class PlanEntitlementPrivilegeResponse(BaseResponseModel):
    code: Optional[str]
    name: Optional[str]
    value_type: Optional[str]
    config: Optional[Dict[str, Any]]
    value: Any


class PlanEntitlementPrivilegesResponse(BaseResponseModel):
    __root__: List[PlanEntitlementPrivilegeResponse]


class PlanEntitlementResponse(BaseResponseModel):
    code: Optional[str]
    name: Optional[str]
    description: Optional[str]
    privileges: Optional[PlanEntitlementPrivilegesResponse]


class PlanEntitlementsResponse(BaseResponseModel):
    __root__: List[PlanEntitlementResponse]


class SubscriptionEntitlementPrivilegeResponse(BaseResponseModel):
    code: Optional[str]
    name: Optional[str]
    value_type: Optional[str]
    config: Optional[Dict[str, Any]]
    value: Any
    plan_value: Any
    override_value: Any


class SubscriptionEntitlementPrivilegesResponse(BaseResponseModel):
    __root__: List[SubscriptionEntitlementPrivilegeResponse]


class SubscriptionEntitlementResponse(BaseResponseModel):
    code: Optional[str]
    name: Optional[str]
    description: Optional[str]
    privileges: Optional[SubscriptionEntitlementPrivilegesResponse]
    overrides: Optional[Dict[str, Any]]


class SubscriptionEntitlementsResponse(BaseResponseModel):
    __root__: List[SubscriptionEntitlementResponse]
