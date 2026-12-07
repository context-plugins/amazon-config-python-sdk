from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_type_evaluation import ComplianceTypeEvaluationOrStr


class Evaluation(SdkBaseModel):
    compliance_resource_type: str = Field(alias="ComplianceResourceType")
    """The type of Amazon Web Services resource that was evaluated."""

    compliance_resource_id: str = Field(alias="ComplianceResourceId")
    """The ID of the Amazon Web Services resource that was evaluated."""

    compliance_type: ComplianceTypeEvaluationOrStr = Field(alias="ComplianceType")
    """Indicates whether the Amazon Web Services resource complies with the Config rule that it was evaluated against.
    For the Evaluation data type, Config supports only the COMPLIANT, NON_COMPLIANT, and NOT_APPLICABLE values. Config
    does not support the INSUFFICIENT_DATA value for this data type. Similarly, Config does not accept INSUFFICIENT_DATA
    as the value for ComplianceType from a PutEvaluations request. For example, an Lambda function for a custom Config
    rule cannot pass an INSUFFICIENT_DATA value to Config."""

    annotation: Optional[str] = Field(default=UNSET, alias="Annotation")
    """Supplementary information about how the evaluation determined the compliance."""

    ordering_timestamp: RFC3339DateTime = Field(alias="OrderingTimestamp")
    """The time of the event in Config that triggered the evaluation. For event-based evaluations, the time indicates
    when Config created the configuration item that triggered the evaluation. For periodic evaluations, the time
    indicates when Config triggered the evaluation at the frequency that you specified (for example, every 24 hours)."""


class EvaluationDict(TypedDict):
    compliance_resource_type: str
    compliance_resource_id: str
    compliance_type: ComplianceTypeEvaluationOrStr
    annotation: NotRequired[str]
    ordering_timestamp: RFC3339DateTime
