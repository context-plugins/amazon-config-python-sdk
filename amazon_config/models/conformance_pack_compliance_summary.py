from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.conformance_pack_compliance_status import ConformancePackComplianceStatusOrStr


class ConformancePackComplianceSummary(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """The name of the conformance pack name."""

    conformance_pack_compliance_status: ConformancePackComplianceStatusOrStr = Field(
        alias="ConformancePackComplianceStatus"
    )
    """The status of the conformance pack."""


class ConformancePackComplianceSummaryDict(TypedDict):
    conformance_pack_name: str
    conformance_pack_compliance_status: ConformancePackComplianceStatusOrStr
