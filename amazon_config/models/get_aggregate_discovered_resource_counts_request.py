from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group_by_key_get_aggregate_discovered_resource_counts_request import (
    GroupByKeyGetAggregateDiscoveredResourceCountsRequestOrStr,
)
from .resource_count_filters import ResourceCountFilters, ResourceCountFiltersDict


class GetAggregateDiscoveredResourceCountsRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    filters: Optional[ResourceCountFilters] = Field(default=UNSET, alias="Filters")
    group_by_key: Optional[GroupByKeyGetAggregateDiscoveredResourceCountsRequestOrStr] = Field(
        default=UNSET, alias="GroupByKey"
    )
    """The key to group the resource counts."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of GroupedResourceCount objects returned on each page. The default is 1000. You cannot specify
    a number greater than 1000. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateDiscoveredResourceCountsRequestDict(TypedDict):
    configuration_aggregator_name: str
    filters: NotRequired[ResourceCountFiltersDict]
    group_by_key: NotRequired[GroupByKeyGetAggregateDiscoveredResourceCountsRequestOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
