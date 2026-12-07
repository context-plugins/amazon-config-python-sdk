from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConfigurationAggregatorsRequest(SdkBaseModel):
    configuration_aggregator_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigurationAggregatorNames")
    """The name of the configuration aggregators."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of configuration aggregators returned on each page. The default is maximum. If you specify 0,
    Config uses the default."""


class DescribeConfigurationAggregatorsRequestDict(TypedDict):
    configuration_aggregator_names: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
