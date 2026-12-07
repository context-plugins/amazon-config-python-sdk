from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grouped_resource_count import GroupedResourceCount, GroupedResourceCountDict


class GetAggregateDiscoveredResourceCountsResponse(SdkBaseModel):
    total_discovered_resources: int = Field(alias="TotalDiscoveredResources")
    """The total number of resources that are present in an aggregator with the filters that you provide."""

    group_by_key: Optional[str] = Field(default=UNSET, alias="GroupByKey")
    """The key passed into the request object. If GroupByKey is not provided, the result will be empty."""

    grouped_resource_counts: Optional[list[GroupedResourceCount]] = Field(default=UNSET, alias="GroupedResourceCounts")
    """Returns a list of GroupedResourceCount objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateDiscoveredResourceCountsResponseDict(TypedDict):
    total_discovered_resources: int
    group_by_key: NotRequired[str]
    grouped_resource_counts: NotRequired[list[GroupedResourceCountDict]]
    next_token: NotRequired[str]
