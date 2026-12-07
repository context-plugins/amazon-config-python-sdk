from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregated_source_status import AggregatedSourceStatus, AggregatedSourceStatusDict


class DescribeConfigurationAggregatorSourcesStatusResponse(SdkBaseModel):
    aggregated_source_status_list: Optional[list[AggregatedSourceStatus]] = Field(
        default=UNSET, alias="AggregatedSourceStatusList"
    )
    """Returns an AggregatedSourceStatus object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeConfigurationAggregatorSourcesStatusResponseDict(TypedDict):
    aggregated_source_status_list: NotRequired[list[AggregatedSourceStatusDict]]
    next_token: NotRequired[str]
