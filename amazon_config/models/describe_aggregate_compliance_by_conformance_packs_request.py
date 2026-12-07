from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_conformance_pack_compliance_filters import (
    AggregateConformancePackComplianceFilters,
    AggregateConformancePackComplianceFiltersDict,
)


class DescribeAggregateComplianceByConformancePacksRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    filters: Optional[AggregateConformancePackComplianceFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of conformance packs compliance details returned on each page. The default is maximum. If you
    specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregateComplianceByConformancePacksRequestDict(TypedDict):
    configuration_aggregator_name: str
    filters: NotRequired[AggregateConformancePackComplianceFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
