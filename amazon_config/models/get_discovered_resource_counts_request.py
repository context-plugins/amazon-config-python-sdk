from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDiscoveredResourceCountsRequest(SdkBaseModel):
    resource_types: Optional[list[str]] = Field(default=UNSET, alias="resourceTypes")
    """The comma-separated list that specifies the resource types that you want Config to return (for example,
    "AWS::EC2::Instance", "AWS::IAM::User"). If a value for resourceTypes is not specified, Config returns all resource
    types that Config is recording in the region for your account. If the configuration recorder is turned off, Config
    returns an empty list of ResourceCount objects. If the configuration recorder is not recording a specific resource
    type (for example, S3 buckets), that resource type is not returned in the list of ResourceCount objects."""

    limit: Optional[int] = UNSET
    """The maximum number of ResourceCount objects returned on each page. The default is 100. You cannot specify a
    number greater than 100. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetDiscoveredResourceCountsRequestDict(TypedDict):
    resource_types: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
