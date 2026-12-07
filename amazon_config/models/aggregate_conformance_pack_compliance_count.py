from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AggregateConformancePackComplianceCount(SdkBaseModel):
    compliant_conformance_pack_count: Optional[int] = Field(default=UNSET, alias="CompliantConformancePackCount")
    """Number of compliant conformance packs."""

    non_compliant_conformance_pack_count: Optional[int] = Field(default=UNSET, alias="NonCompliantConformancePackCount")
    """Number of noncompliant conformance packs."""


class AggregateConformancePackComplianceCountDict(TypedDict):
    compliant_conformance_pack_count: NotRequired[int]
    non_compliant_conformance_pack_count: NotRequired[int]
