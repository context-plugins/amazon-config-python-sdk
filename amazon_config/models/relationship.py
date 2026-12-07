from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_relationship import ResourceTypeRelationshipOrStr


class Relationship(SdkBaseModel):
    resource_type: Optional[ResourceTypeRelationshipOrStr] = Field(default=UNSET, alias="resourceType")
    """The resource type of the related resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the related resource (for example, sg-xxxxxx)."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The custom name of the related resource, if available."""

    relationship_name: Optional[str] = Field(default=UNSET, alias="relationshipName")
    """The type of relationship with the related resource."""


class RelationshipDict(TypedDict):
    resource_type: NotRequired[ResourceTypeRelationshipOrStr]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    relationship_name: NotRequired[str]
