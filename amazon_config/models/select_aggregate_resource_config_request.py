from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SelectAggregateResourceConfigRequest(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """The SQL query SELECT command."""

    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of query results returned on each page."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of query results returned on each page. Config also allows the Limit request parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class SelectAggregateResourceConfigRequestDict(TypedDict):
    expression: str
    configuration_aggregator_name: str
    limit: NotRequired[int]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
