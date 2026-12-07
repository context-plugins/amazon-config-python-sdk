from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_conformance_pack_compliance_summary import (
    AggregateConformancePackComplianceSummary,
    AggregateConformancePackComplianceSummaryDict,
)


class GetAggregateConformancePackComplianceSummaryResponse(SdkBaseModel):
    aggregate_conformance_pack_compliance_summaries: Optional[list[AggregateConformancePackComplianceSummary]] = Field(
        default=UNSET, alias="AggregateConformancePackComplianceSummaries"
    )
    """Returns a list of AggregateConformancePackComplianceSummary object."""

    group_by_key: Optional[str] = Field(default=UNSET, alias="GroupByKey")
    """Groups the result based on Amazon Web Services account ID or Amazon Web Services Region."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateConformancePackComplianceSummaryResponseDict(TypedDict):
    aggregate_conformance_pack_compliance_summaries: NotRequired[list[AggregateConformancePackComplianceSummaryDict]]
    group_by_key: NotRequired[str]
    next_token: NotRequired[str]
