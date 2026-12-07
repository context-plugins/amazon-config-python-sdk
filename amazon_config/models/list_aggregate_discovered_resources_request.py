from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_variant_fbdqpx import ResourceTypeVariantFbdqpxOrStr
from .resource_filters import ResourceFilters, ResourceFiltersDict


class ListAggregateDiscoveredResourcesRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    resource_type: ResourceTypeVariantFbdqpxOrStr = Field(alias="ResourceType")
    """The type of resources that you want Config to list in the response."""

    filters: Optional[ResourceFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of resource identifiers returned on each page. You cannot specify a number greater than 100.
    If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListAggregateDiscoveredResourcesRequestDict(TypedDict):
    configuration_aggregator_name: str
    resource_type: ResourceTypeVariantFbdqpxOrStr
    filters: NotRequired[ResourceFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
