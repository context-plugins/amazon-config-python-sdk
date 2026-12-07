from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_aggregation_request import PendingAggregationRequest, PendingAggregationRequestDict


class DescribePendingAggregationRequestsResponse(SdkBaseModel):
    pending_aggregation_requests: Optional[list[PendingAggregationRequest]] = Field(
        default=UNSET, alias="PendingAggregationRequests"
    )
    """Returns a PendingAggregationRequests object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribePendingAggregationRequestsResponseDict(TypedDict):
    pending_aggregation_requests: NotRequired[list[PendingAggregationRequestDict]]
    next_token: NotRequired[str]
