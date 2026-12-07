from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeAggregationAuthorizationsRequest(SdkBaseModel):
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of AggregationAuthorizations returned on each page. The default is maximum. If you specify 0,
    Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregationAuthorizationsRequestDict(TypedDict):
    limit: NotRequired[int]
    next_token: NotRequired[str]
