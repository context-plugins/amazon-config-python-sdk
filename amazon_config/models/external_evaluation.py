from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compliance_type_external_evaluation import ComplianceTypeExternalEvaluationOrStr


class ExternalEvaluation(SdkBaseModel):
    compliance_resource_type: str = Field(alias="ComplianceResourceType")
    """The evaluated compliance resource type. Config accepts AWS::::Account resource type."""

    compliance_resource_id: str = Field(alias="ComplianceResourceId")
    """The evaluated compliance resource ID. Config accepts only Amazon Web Services account ID."""

    compliance_type: ComplianceTypeExternalEvaluationOrStr = Field(alias="ComplianceType")
    """The compliance of the Amazon Web Services resource. The valid values are COMPLIANT, NON_COMPLIANT, and
    NOT_APPLICABLE."""

    annotation: Optional[str] = Field(default=UNSET, alias="Annotation")
    """Supplementary information about the reason of compliance. For example, this task was completed on a specific
    date."""

    ordering_timestamp: RFC3339DateTime = Field(alias="OrderingTimestamp")
    """The time when the compliance was recorded."""


class ExternalEvaluationDict(TypedDict):
    compliance_resource_type: str
    compliance_resource_id: str
    compliance_type: ComplianceTypeExternalEvaluationOrStr
    annotation: NotRequired[str]
    ordering_timestamp: RFC3339DateTime
