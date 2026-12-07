from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_type_evaluation_result import ComplianceTypeEvaluationResultOrStr
from .evaluation_result_identifier import EvaluationResultIdentifier, EvaluationResultIdentifierDict


class EvaluationResult(SdkBaseModel):
    evaluation_result_identifier: Optional[EvaluationResultIdentifier] = Field(
        default=UNSET, alias="EvaluationResultIdentifier"
    )
    compliance_type: Optional[ComplianceTypeEvaluationResultOrStr] = Field(default=UNSET, alias="ComplianceType")
    """Indicates whether the Amazon Web Services resource complies with the Config rule that evaluated it. For the
    EvaluationResult data type, Config supports only the COMPLIANT, NON_COMPLIANT, and NOT_APPLICABLE values. Config
    does not support the INSUFFICIENT_DATA value for the EvaluationResult data type."""

    result_recorded_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ResultRecordedTime")
    """The time when Config recorded the evaluation result."""

    config_rule_invoked_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConfigRuleInvokedTime")
    """The time when the Config rule evaluated the Amazon Web Services resource."""

    annotation: Optional[str] = Field(default=UNSET, alias="Annotation")
    """Supplementary information about how the evaluation determined the compliance."""

    result_token: Optional[str] = Field(default=UNSET, alias="ResultToken")
    """An encrypted token that associates an evaluation with an Config rule. The token identifies the rule, the Amazon
    Web Services resource being evaluated, and the event that triggered the evaluation."""


class EvaluationResultDict(TypedDict):
    evaluation_result_identifier: NotRequired[EvaluationResultIdentifierDict]
    compliance_type: NotRequired[ComplianceTypeEvaluationResultOrStr]
    result_recorded_time: NotRequired[RFC3339DateTime]
    config_rule_invoked_time: NotRequired[RFC3339DateTime]
    annotation: NotRequired[str]
    result_token: NotRequired[str]
