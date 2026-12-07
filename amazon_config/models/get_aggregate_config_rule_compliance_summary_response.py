from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_compliance_count import AggregateComplianceCount, AggregateComplianceCountDict


class GetAggregateConfigRuleComplianceSummaryResponse(SdkBaseModel):
    group_by_key: Optional[str] = Field(default=UNSET, alias="GroupByKey")
    """Groups the result based on ACCOUNT_ID or AWS_REGION."""

    aggregate_compliance_counts: Optional[list[AggregateComplianceCount]] = Field(
        default=UNSET, alias="AggregateComplianceCounts"
    )
    """Returns a list of AggregateComplianceCounts object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateConfigRuleComplianceSummaryResponseDict(TypedDict):
    group_by_key: NotRequired[str]
    aggregate_compliance_counts: NotRequired[list[AggregateComplianceCountDict]]
    next_token: NotRequired[str]
