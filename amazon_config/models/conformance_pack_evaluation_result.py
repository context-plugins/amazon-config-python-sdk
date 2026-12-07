from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_type_conformance_pack_evaluation_result import ComplianceTypeConformancePackEvaluationResultOrStr
from .evaluation_result_identifier import EvaluationResultIdentifier, EvaluationResultIdentifierDict


class ConformancePackEvaluationResult(SdkBaseModel):
    compliance_type: ComplianceTypeConformancePackEvaluationResultOrStr = Field(alias="ComplianceType")
    """The compliance type. The allowed values are COMPLIANT and NON_COMPLIANT. INSUFFICIENT_DATA is not supported."""

    evaluation_result_identifier: EvaluationResultIdentifier = Field(alias="EvaluationResultIdentifier")
    config_rule_invoked_time: RFC3339DateTime = Field(alias="ConfigRuleInvokedTime")
    """The time when Config rule evaluated Amazon Web Services resource."""

    result_recorded_time: RFC3339DateTime = Field(alias="ResultRecordedTime")
    """The time when Config recorded the evaluation result."""

    annotation: Optional[str] = Field(default=UNSET, alias="Annotation")
    """Supplementary information about how the evaluation determined the compliance."""


class ConformancePackEvaluationResultDict(TypedDict):
    compliance_type: ComplianceTypeConformancePackEvaluationResultOrStr
    evaluation_result_identifier: EvaluationResultIdentifierDict
    config_rule_invoked_time: RFC3339DateTime
    result_recorded_time: RFC3339DateTime
    annotation: NotRequired[str]
