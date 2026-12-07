from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation import Evaluation, EvaluationDict


class PutEvaluationsRequest(SdkBaseModel):
    evaluations: Optional[list[Evaluation]] = Field(default=UNSET, alias="Evaluations")
    """The assessments that the Lambda function performs. Each evaluation identifies an Amazon Web Services resource and
    indicates whether it complies with the Config rule that invokes the Lambda function."""

    result_token: str = Field(alias="ResultToken")
    """An encrypted token that associates an evaluation with an Config rule. Identifies the rule and the event that
    triggered the evaluation."""

    test_mode: Optional[bool] = Field(default=UNSET, alias="TestMode")
    """Use this parameter to specify a test run for PutEvaluations. You can verify whether your Lambda function will
    deliver evaluation results to Config. No updates occur to your existing evaluations, and evaluation results are not
    sent to Config. When TestMode is true, PutEvaluations doesn't require a valid value for the ResultToken parameter,
    but the value cannot be null."""


class PutEvaluationsRequestDict(TypedDict):
    evaluations: NotRequired[list[EvaluationDict]]
    result_token: str
    test_mode: NotRequired[bool]
