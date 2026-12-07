from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_compliance_score import ConformancePackComplianceScore, ConformancePackComplianceScoreDict


class ListConformancePackComplianceScoresResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string that you can use to get the next page of results in a paginated response."""

    conformance_pack_compliance_scores: list[ConformancePackComplianceScore] = Field(
        alias="ConformancePackComplianceScores"
    )
    """A list of ConformancePackComplianceScore objects."""


class ListConformancePackComplianceScoresResponseDict(TypedDict):
    next_token: NotRequired[str]
    conformance_pack_compliance_scores: list[ConformancePackComplianceScoreDict]
