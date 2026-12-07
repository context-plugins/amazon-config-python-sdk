from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .evaluation_result_qualifier import EvaluationResultQualifier, EvaluationResultQualifierDict


class EvaluationResultIdentifier(SdkBaseModel):
    evaluation_result_qualifier: Optional[EvaluationResultQualifier] = Field(
        default=UNSET, alias="EvaluationResultQualifier"
    )
    ordering_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OrderingTimestamp")
    """The time of the event that triggered the evaluation of your Amazon Web Services resources. The time can indicate
    when Config delivered a configuration item change notification, or it can indicate when Config delivered the
    configuration snapshot, depending on which event triggered the evaluation."""

    resource_evaluation_id: Optional[str] = Field(default=UNSET, alias="ResourceEvaluationId")
    """A Unique ID for an evaluation result."""


class EvaluationResultIdentifierDict(TypedDict):
    evaluation_result_qualifier: NotRequired[EvaluationResultQualifierDict]
    ordering_timestamp: NotRequired[RFC3339DateTime]
    resource_evaluation_id: NotRequired[str]
