from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_evaluation_result import AggregateEvaluationResult, AggregateEvaluationResultDict


class GetAggregateComplianceDetailsByConfigRuleResponse(SdkBaseModel):
    aggregate_evaluation_results: Optional[list[AggregateEvaluationResult]] = Field(
        default=UNSET, alias="AggregateEvaluationResults"
    )
    """Returns an AggregateEvaluationResults object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateComplianceDetailsByConfigRuleResponseDict(TypedDict):
    aggregate_evaluation_results: NotRequired[list[AggregateEvaluationResultDict]]
    next_token: NotRequired[str]
