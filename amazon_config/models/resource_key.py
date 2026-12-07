from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_type_variant_tweggi import ResourceTypeVariantTweggiOrStr


class ResourceKey(SdkBaseModel):
    resource_type: ResourceTypeVariantTweggiOrStr = Field(alias="resourceType")
    """The resource type."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource (for example., sg-xxxxxx)."""


class ResourceKeyDict(TypedDict):
    resource_type: ResourceTypeVariantTweggiOrStr
    resource_id: str
