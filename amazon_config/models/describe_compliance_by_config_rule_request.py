from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_variant_ihvuir import ComplianceTypeVariantIhvuirOrStr


class DescribeComplianceByConfigRuleRequest(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """Specify one or more Config rule names to filter the results by rule."""

    compliance_types: Optional[list[ComplianceTypeVariantIhvuirOrStr]] = Field(default=UNSET, alias="ComplianceTypes")
    """Filters the results by compliance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeComplianceByConfigRuleRequestDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
    compliance_types: NotRequired[list[ComplianceTypeVariantIhvuirOrStr]]
    next_token: NotRequired[str]
