from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_result import EvaluationResult, EvaluationResultDict


class GetComplianceDetailsByResourceResponse(SdkBaseModel):
    evaluation_results: Optional[list[EvaluationResult]] = Field(default=UNSET, alias="EvaluationResults")
    """Indicates whether the specified Amazon Web Services resource complies each Config rule."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class GetComplianceDetailsByResourceResponseDict(TypedDict):
    evaluation_results: NotRequired[list[EvaluationResultDict]]
    next_token: NotRequired[str]
