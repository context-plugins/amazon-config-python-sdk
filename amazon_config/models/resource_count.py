from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_resource_count import ResourceTypeResourceCountOrStr


class ResourceCount(SdkBaseModel):
    resource_type: Optional[ResourceTypeResourceCountOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type (for example, "AWS::EC2::Instance")."""

    count: Optional[int] = UNSET
    """The number of resources."""


class ResourceCountDict(TypedDict):
    resource_type: NotRequired[ResourceTypeResourceCountOrStr]
    count: NotRequired[int]
