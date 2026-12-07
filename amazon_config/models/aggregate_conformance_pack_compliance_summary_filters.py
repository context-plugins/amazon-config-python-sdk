from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AggregateConformancePackComplianceSummaryFilters(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit Amazon Web Services account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source Amazon Web Services Region from where the data is aggregated."""


class AggregateConformancePackComplianceSummaryFiltersDict(TypedDict):
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
