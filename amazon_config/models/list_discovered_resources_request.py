from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_variant_fbdqpx import ResourceTypeVariantFbdqpxOrStr


class ListDiscoveredResourcesRequest(SdkBaseModel):
    resource_type: ResourceTypeVariantFbdqpxOrStr = Field(alias="resourceType")
    """The type of resources that you want Config to list in the response."""

    resource_ids: Optional[list[str]] = Field(default=UNSET, alias="resourceIds")
    """The IDs of only those resources that you want Config to list in the response. If you do not specify this
    parameter, Config lists all resources of the specified type that it has discovered. You can list a minimum of 1
    resourceID and a maximum of 20 resourceIds."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The custom name of only those resources that you want Config to list in the response. If you do not specify this
    parameter, Config lists all resources of the specified type that it has discovered."""

    limit: Optional[int] = UNSET
    """The maximum number of resource identifiers returned on each page. The default is 100. You cannot specify a number
    greater than 100. If you specify 0, Config uses the default."""

    include_deleted_resources: Optional[bool] = Field(default=UNSET, alias="includeDeletedResources")
    """Specifies whether Config includes deleted resources in the results. By default, deleted resources are not
    included."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListDiscoveredResourcesRequestDict(TypedDict):
    resource_type: ResourceTypeVariantFbdqpxOrStr
    resource_ids: NotRequired[list[str]]
    resource_name: NotRequired[str]
    limit: NotRequired[int]
    include_deleted_resources: NotRequired[bool]
    next_token: NotRequired[str]
