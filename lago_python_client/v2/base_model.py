from lago_python_client.base_model import BaseModel

try:
    from pydantic.v1 import Field, StrictBool, StrictFloat, StrictInt, StrictStr, root_validator
except ImportError:
    from pydantic import Field, StrictBool, StrictFloat, StrictInt, StrictStr, root_validator

__all__ = [
    "Field",
    "StrictBool",
    "StrictFloat",
    "StrictInt",
    "StrictStr",
    "V2Model",
    "V2ResponseModel",
    "root_validator",
]


class V2Model(BaseModel):
    """Shared configuration for the OpenAPI v2 models."""

    class Config:
        extra = "allow"
        allow_population_by_field_name = True
        smart_union = True


class V2ResponseModel(V2Model):
    class Config(V2Model.Config):
        frozen = True
