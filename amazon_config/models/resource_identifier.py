from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_resource_identifier import ResourceTypeResourceIdentifierOrStr


class ResourceIdentifier(SdkBaseModel):
    resource_type: Optional[ResourceTypeResourceIdentifierOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource (for example, sg-xxxxxx)."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The custom name of the resource (if available)."""

    resource_deletion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="resourceDeletionTime")
    """The time that the resource was deleted."""


class ResourceIdentifierDict(TypedDict):
    resource_type: NotRequired[ResourceTypeResourceIdentifierOrStr]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    resource_deletion_time: NotRequired[RFC3339DateTime]
