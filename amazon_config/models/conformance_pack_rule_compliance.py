from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_conformance_pack_rule_compliance import ComplianceTypeConformancePackRuleComplianceOrStr


class ConformancePackRuleCompliance(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """Name of the Config rule."""

    compliance_type: Optional[ComplianceTypeConformancePackRuleComplianceOrStr] = Field(
        default=UNSET, alias="ComplianceType"
    )
    """Compliance of the Config rule."""

    controls: Optional[list[str]] = Field(default=UNSET, alias="Controls")
    """Controls for the conformance pack. A control is a process to prevent or detect problems while meeting objectives.
    A control can align with a specific compliance regime or map to internal controls defined by an organization."""


class ConformancePackRuleComplianceDict(TypedDict):
    config_rule_name: NotRequired[str]
    compliance_type: NotRequired[ComplianceTypeConformancePackRuleComplianceOrStr]
    controls: NotRequired[list[str]]
