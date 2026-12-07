from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_evaluation_result import ConformancePackEvaluationResult, ConformancePackEvaluationResultDict


class GetConformancePackComplianceDetailsResponse(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    conformance_pack_rule_evaluation_results: Optional[list[ConformancePackEvaluationResult]] = Field(
        default=UNSET, alias="ConformancePackRuleEvaluationResults"
    )
    """Returns a list of ConformancePackEvaluationResult objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class GetConformancePackComplianceDetailsResponseDict(TypedDict):
    conformance_pack_name: str
    conformance_pack_rule_evaluation_results: NotRequired[list[ConformancePackEvaluationResultDict]]
    next_token: NotRequired[str]
