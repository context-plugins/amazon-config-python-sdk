from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.evaluation_mode import EvaluationModeOrStr


class ResourceEvaluation(SdkBaseModel):
    resource_evaluation_id: Optional[str] = Field(default=UNSET, alias="ResourceEvaluationId")
    """The ResourceEvaluationId of a evaluation."""

    evaluation_mode: Optional[EvaluationModeOrStr] = Field(default=UNSET, alias="EvaluationMode")
    """The mode of an evaluation. The valid values are Detective or Proactive."""

    evaluation_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EvaluationStartTimestamp")
    """The starting time of an execution."""


class ResourceEvaluationDict(TypedDict):
    resource_evaluation_id: NotRequired[str]
    evaluation_mode: NotRequired[EvaluationModeOrStr]
    evaluation_start_timestamp: NotRequired[RFC3339DateTime]
