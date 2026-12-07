from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_evaluation_status import StatusEvaluationStatusOrStr


class EvaluationStatus(SdkBaseModel):
    status: StatusEvaluationStatusOrStr = Field(alias="Status")
    """The status of an execution. The valid values are In_Progress, Succeeded or Failed."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """An explanation for failed execution status."""


class EvaluationStatusDict(TypedDict):
    status: StatusEvaluationStatusOrStr
    failure_reason: NotRequired[str]
