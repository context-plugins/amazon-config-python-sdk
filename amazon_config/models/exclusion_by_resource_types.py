from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_variant_rnfxzq import ResourceTypeVariantRnfxzqOrStr


class ExclusionByResourceTypes(SdkBaseModel):
    resource_types: Optional[list[ResourceTypeVariantRnfxzqOrStr]] = Field(default=UNSET, alias="resourceTypes")
    """A comma-separated list of resource types to exclude from recording by the configuration recorder."""


class ExclusionByResourceTypesDict(TypedDict):
    resource_types: NotRequired[list[ResourceTypeVariantRnfxzqOrStr]]
