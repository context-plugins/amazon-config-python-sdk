from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation import Evaluation, EvaluationDict


class PutEvaluationsResponse(SdkBaseModel):
    failed_evaluations: Optional[list[Evaluation]] = Field(default=UNSET, alias="FailedEvaluations")
    """Requests that failed because of a client or server error."""


class PutEvaluationsResponseDict(TypedDict):
    failed_evaluations: NotRequired[list[EvaluationDict]]
