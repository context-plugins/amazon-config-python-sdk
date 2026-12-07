from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_result import EvaluationResult, EvaluationResultDict


class GetComplianceDetailsByConfigRuleResponse(SdkBaseModel):
    evaluation_results: Optional[list[EvaluationResult]] = Field(default=UNSET, alias="EvaluationResults")
    """Indicates whether the Amazon Web Services resource complies with the specified Config rule."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class GetComplianceDetailsByConfigRuleResponseDict(TypedDict):
    evaluation_results: NotRequired[list[EvaluationResultDict]]
    next_token: NotRequired[str]
