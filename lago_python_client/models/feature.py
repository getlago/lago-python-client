from typing import Any, Dict, List, Optional

from lago_python_client.base_model import BaseModel

from ..base_model import BaseResponseModel


class FeaturePrivilege(BaseModel):
    code: str
    name: Optional[str]
    value_type: Optional[str]
    config: Optional[Dict[str, Any]]


class FeaturePrivileges(BaseModel):
    __root__: List[FeaturePrivilege]


class Feature(BaseModel):
    code: str
    name: Optional[str]
    description: Optional[str]
    privileges: Optional[FeaturePrivileges]


class FeatureResponse(BaseResponseModel):
    lago_id: Optional[str]
    code: str
    name: Optional[str]
    description: Optional[str]
    privileges: Optional[FeaturePrivileges]
    created_at: Optional[str]


class Features(BaseModel):
    __root__: List[Feature]
