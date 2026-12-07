from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_compliance_summary import ConformancePackComplianceSummary, ConformancePackComplianceSummaryDict


class GetConformancePackComplianceSummaryResponse(SdkBaseModel):
    conformance_pack_compliance_summary_list: Optional[list[ConformancePackComplianceSummary]] = Field(
        default=UNSET, alias="ConformancePackComplianceSummaryList"
    )
    """A list of ConformancePackComplianceSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetConformancePackComplianceSummaryResponseDict(TypedDict):
    conformance_pack_compliance_summary_list: NotRequired[list[ConformancePackComplianceSummaryDict]]
    next_token: NotRequired[str]
