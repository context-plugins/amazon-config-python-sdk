from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_rule_compliance import ConformancePackRuleCompliance, ConformancePackRuleComplianceDict


class DescribeConformancePackComplianceResponse(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    conformance_pack_rule_compliance_list: list[ConformancePackRuleCompliance] = Field(
        alias="ConformancePackRuleComplianceList"
    )
    """Returns a list of ConformancePackRuleCompliance objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeConformancePackComplianceResponseDict(TypedDict):
    conformance_pack_name: str
    conformance_pack_rule_compliance_list: list[ConformancePackRuleComplianceDict]
    next_token: NotRequired[str]
