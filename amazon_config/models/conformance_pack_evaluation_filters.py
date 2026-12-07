from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_variant_oggfop import ComplianceTypeVariantOggfopOrStr


class ConformancePackEvaluationFilters(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """Filters the results by Config rule names."""

    compliance_type: Optional[ComplianceTypeVariantOggfopOrStr] = Field(default=UNSET, alias="ComplianceType")
    """Filters the results by compliance. The allowed values are COMPLIANT and NON_COMPLIANT. INSUFFICIENT_DATA is not
    supported."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Filters the results by the resource type (for example, "AWS::EC2::Instance")."""

    resource_ids: Optional[list[str]] = Field(default=UNSET, alias="ResourceIds")
    """Filters the results by resource IDs. This is valid only when you provide resource type. If there is no resource
    type, you will see an error."""


class ConformancePackEvaluationFiltersDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
    compliance_type: NotRequired[ComplianceTypeVariantOggfopOrStr]
    resource_type: NotRequired[str]
    resource_ids: NotRequired[list[str]]
