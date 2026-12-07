from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_without_notapplicable import ComplianceTypeWithoutNotapplicableOrStr


class AggregateConformancePackComplianceFilters(SdkBaseModel):
    conformance_pack_name: Optional[str] = Field(default=UNSET, alias="ConformancePackName")
    """The name of the conformance pack."""

    compliance_type: Optional[ComplianceTypeWithoutNotapplicableOrStr] = Field(default=UNSET, alias="ComplianceType")
    """The compliance status of the conformance pack."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit Amazon Web Services account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source Amazon Web Services Region from where the data is aggregated."""


class AggregateConformancePackComplianceFiltersDict(TypedDict):
    conformance_pack_name: NotRequired[str]
    compliance_type: NotRequired[ComplianceTypeWithoutNotapplicableOrStr]
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
