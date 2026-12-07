from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_get_resource_evaluation_summary_response import (
    ComplianceGetResourceEvaluationSummaryResponseOrStr,
)
from .enums.evaluation_mode_get_resource_evaluation_summary_response import (
    EvaluationModeGetResourceEvaluationSummaryResponseOrStr,
)
from .evaluation_context import EvaluationContext, EvaluationContextDict
from .evaluation_status import EvaluationStatus, EvaluationStatusDict
from .resource_details import ResourceDetails, ResourceDetailsDict


class GetResourceEvaluationSummaryResponse(SdkBaseModel):
    resource_evaluation_id: Optional[str] = Field(default=UNSET, alias="ResourceEvaluationId")
    """The unique ResourceEvaluationId of Amazon Web Services resource execution for which you want to retrieve the
    evaluation summary."""

    evaluation_mode: Optional[EvaluationModeGetResourceEvaluationSummaryResponseOrStr] = Field(
        default=UNSET, alias="EvaluationMode"
    )
    """Lists results of the mode that you requested to retrieve the resource evaluation summary. The valid values are
    Detective or Proactive."""

    evaluation_status: Optional[EvaluationStatus] = Field(default=UNSET, alias="EvaluationStatus")
    evaluation_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EvaluationStartTimestamp")
    """The start timestamp when Config rule starts evaluating compliance for the provided resource details."""

    compliance: Optional[ComplianceGetResourceEvaluationSummaryResponseOrStr] = Field(default=UNSET, alias="Compliance")
    """The compliance status of the resource evaluation summary."""

    evaluation_context: Optional[EvaluationContext] = Field(default=UNSET, alias="EvaluationContext")
    resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="ResourceDetails")


class GetResourceEvaluationSummaryResponseDict(TypedDict):
    resource_evaluation_id: NotRequired[str]
    evaluation_mode: NotRequired[EvaluationModeGetResourceEvaluationSummaryResponseOrStr]
    evaluation_status: NotRequired[EvaluationStatusDict]
    evaluation_start_timestamp: NotRequired[RFC3339DateTime]
    compliance: NotRequired[ComplianceGetResourceEvaluationSummaryResponseOrStr]
    evaluation_context: NotRequired[EvaluationContextDict]
    resource_details: NotRequired[ResourceDetailsDict]
