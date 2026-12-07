from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_status import UpdateStatusOrStr


class DescribeConfigurationAggregatorSourcesStatusRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    update_status: Optional[list[UpdateStatusOrStr]] = Field(default=UNSET, alias="UpdateStatus")
    """Filters the status type. Valid value FAILED indicates errors while moving data. Valid value SUCCEEDED indicates
    the data was successfully moved. Valid value OUTDATED indicates the data is not the most recent."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of AggregatorSourceStatus returned on each page. The default is maximum. If you specify 0,
    Config uses the default."""


class DescribeConfigurationAggregatorSourcesStatusRequestDict(TypedDict):
    configuration_aggregator_name: str
    update_status: NotRequired[list[UpdateStatusOrStr]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
