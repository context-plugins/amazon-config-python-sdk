from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_count import ResourceCount, ResourceCountDict


class GetDiscoveredResourceCountsResponse(SdkBaseModel):
    total_discovered_resources: Optional[int] = Field(default=UNSET, alias="totalDiscoveredResources")
    """The total number of resources that Config is recording in the region for your account. If you specify resource
    types in the request, Config returns only the total number of resources for those resource types. Example Config is
    recording three resource types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15
    S3 buckets, for a total of 60 resources. You make a call to the GetDiscoveredResourceCounts action and specify the
    resource type, "AWS::EC2::Instances", in the request. Config returns 25 for totalDiscoveredResources."""

    resource_counts: Optional[list[ResourceCount]] = Field(default=UNSET, alias="resourceCounts")
    """The list of ResourceCount objects. Each object is listed in descending order by the number of resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class GetDiscoveredResourceCountsResponseDict(TypedDict):
    total_discovered_resources: NotRequired[int]
    resource_counts: NotRequired[list[ResourceCountDict]]
    next_token: NotRequired[str]
