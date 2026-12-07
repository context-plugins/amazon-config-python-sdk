from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_variant_oggfop import ComplianceTypeVariantOggfopOrStr


class ConformancePackComplianceFilters(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """Filters the results by Config rule names."""

    compliance_type: Optional[ComplianceTypeVariantOggfopOrStr] = Field(default=UNSET, alias="ComplianceType")
    """Filters the results by compliance. The allowed values are COMPLIANT and NON_COMPLIANT. INSUFFICIENT_DATA is not
    supported."""


class ConformancePackComplianceFiltersDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
    compliance_type: NotRequired[ComplianceTypeVariantOggfopOrStr]
