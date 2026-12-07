from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class ListDiscoveredResourcesResponse(SdkBaseModel):
    resource_identifiers: Optional[list[ResourceIdentifier]] = Field(default=UNSET, alias="resourceIdentifiers")
    """The details that identify a resource that is discovered by Config, including the resource type, ID, and (if
    available) the custom resource name."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class ListDiscoveredResourcesResponseDict(TypedDict):
    resource_identifiers: NotRequired[list[ResourceIdentifierDict]]
    next_token: NotRequired[str]
