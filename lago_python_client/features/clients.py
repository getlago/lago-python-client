from typing import ClassVar, Type

from ..base_client import BaseClient
from ..mixins import (
    CreateCommandMixin,
    DestroyCommandMixin,
    FindAllCommandMixin,
    FindCommandMixin,
    UpdateCommandMixin,
)
from ..models.feature import FeatureResponse


class FeatureClient(
    CreateCommandMixin[FeatureResponse],
    DestroyCommandMixin[FeatureResponse],
    FindAllCommandMixin[FeatureResponse],
    FindCommandMixin[FeatureResponse],
    UpdateCommandMixin[FeatureResponse],
    BaseClient,
):
    API_RESOURCE: ClassVar[str] = "features"
    RESPONSE_MODEL: ClassVar[Type[FeatureResponse]] = FeatureResponse
    ROOT_NAME: ClassVar[str] = "feature"
