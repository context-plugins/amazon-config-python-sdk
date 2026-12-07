from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_authorization import AggregationAuthorization, AggregationAuthorizationDict


class DescribeAggregationAuthorizationsResponse(SdkBaseModel):
    aggregation_authorizations: Optional[list[AggregationAuthorization]] = Field(
        default=UNSET, alias="AggregationAuthorizations"
    )
    """Returns a list of authorizations granted to various aggregator accounts and regions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregationAuthorizationsResponseDict(TypedDict):
    aggregation_authorizations: NotRequired[list[AggregationAuthorizationDict]]
    next_token: NotRequired[str]
