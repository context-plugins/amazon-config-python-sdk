from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_aggregator import ConfigurationAggregator, ConfigurationAggregatorDict


class DescribeConfigurationAggregatorsResponse(SdkBaseModel):
    configuration_aggregators: Optional[list[ConfigurationAggregator]] = Field(
        default=UNSET, alias="ConfigurationAggregators"
    )
    """Returns a ConfigurationAggregators object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeConfigurationAggregatorsResponseDict(TypedDict):
    configuration_aggregators: NotRequired[list[ConfigurationAggregatorDict]]
    next_token: NotRequired[str]
