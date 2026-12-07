from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_conformance_pack_compliance_summary_filters import (
    AggregateConformancePackComplianceSummaryFilters,
    AggregateConformancePackComplianceSummaryFiltersDict,
)
from .enums.group_by_key_get_aggregate_conformance_pack_compliance_summary_request import (
    GroupByKeyGetAggregateConformancePackComplianceSummaryRequestOrStr,
)


class GetAggregateConformancePackComplianceSummaryRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    filters: Optional[AggregateConformancePackComplianceSummaryFilters] = Field(default=UNSET, alias="Filters")
    group_by_key: Optional[GroupByKeyGetAggregateConformancePackComplianceSummaryRequestOrStr] = Field(
        default=UNSET, alias="GroupByKey"
    )
    """Groups the result based on Amazon Web Services account ID or Amazon Web Services Region."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results returned on each page. The default is maximum. If you specify 0, Config uses the
    default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateConformancePackComplianceSummaryRequestDict(TypedDict):
    configuration_aggregator_name: str
    filters: NotRequired[AggregateConformancePackComplianceSummaryFiltersDict]
    group_by_key: NotRequired[GroupByKeyGetAggregateConformancePackComplianceSummaryRequestOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
