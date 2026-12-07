from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_type_aggregate_evaluation_result import ComplianceTypeAggregateEvaluationResultOrStr
from .evaluation_result_identifier import EvaluationResultIdentifier, EvaluationResultIdentifierDict


class AggregateEvaluationResult(SdkBaseModel):
    evaluation_result_identifier: Optional[EvaluationResultIdentifier] = Field(
        default=UNSET, alias="EvaluationResultIdentifier"
    )
    compliance_type: Optional[ComplianceTypeAggregateEvaluationResultOrStr] = Field(
        default=UNSET, alias="ComplianceType"
    )
    """The resource compliance status. For the AggregationEvaluationResult data type, Config supports only the COMPLIANT
    and NON_COMPLIANT. Config does not support the NOT_APPLICABLE and INSUFFICIENT_DATA value."""

    result_recorded_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ResultRecordedTime")
    """The time when Config recorded the aggregate evaluation result."""

    config_rule_invoked_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConfigRuleInvokedTime")
    """The time when the Config rule evaluated the Amazon Web Services resource."""

    annotation: Optional[str] = Field(default=UNSET, alias="Annotation")
    """Supplementary information about how the agrregate evaluation determined the compliance."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source region from where the data is aggregated."""


class AggregateEvaluationResultDict(TypedDict):
    evaluation_result_identifier: NotRequired[EvaluationResultIdentifierDict]
    compliance_type: NotRequired[ComplianceTypeAggregateEvaluationResultOrStr]
    result_recorded_time: NotRequired[RFC3339DateTime]
    config_rule_invoked_time: NotRequired[RFC3339DateTime]
    annotation: NotRequired[str]
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
