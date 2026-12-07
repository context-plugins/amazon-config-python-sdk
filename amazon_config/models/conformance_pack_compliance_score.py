from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ConformancePackComplianceScore(SdkBaseModel):
    score: Optional[str] = Field(default=UNSET, alias="Score")
    """Compliance score for the conformance pack. Conformance packs with no evaluation results will have a compliance
    score of INSUFFICIENT_DATA."""

    conformance_pack_name: Optional[str] = Field(default=UNSET, alias="ConformancePackName")
    """The name of the conformance pack."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time that the conformance pack compliance score was last updated."""


class ConformancePackComplianceScoreDict(TypedDict):
    score: NotRequired[str]
    conformance_pack_name: NotRequired[str]
    last_updated_time: NotRequired[RFC3339DateTime]
