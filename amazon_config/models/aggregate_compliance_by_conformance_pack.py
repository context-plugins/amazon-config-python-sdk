from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_conformance_pack_compliance import (
    AggregateConformancePackCompliance,
    AggregateConformancePackComplianceDict,
)


class AggregateComplianceByConformancePack(SdkBaseModel):
    conformance_pack_name: Optional[str] = Field(default=UNSET, alias="ConformancePackName")
    """The name of the conformance pack."""

    compliance: Optional[AggregateConformancePackCompliance] = Field(default=UNSET, alias="Compliance")
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit Amazon Web Services account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source Amazon Web Services Region from where the data is aggregated."""


class AggregateComplianceByConformancePackDict(TypedDict):
    conformance_pack_name: NotRequired[str]
    compliance: NotRequired[AggregateConformancePackComplianceDict]
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
