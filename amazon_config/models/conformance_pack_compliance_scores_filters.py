from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConformancePackComplianceScoresFilters(SdkBaseModel):
    conformance_pack_names: list[str] = Field(alias="ConformancePackNames")
    """The names of the conformance packs whose compliance scores you want to include in the conformance pack compliance
    score result set. You can include up to 25 conformance packs in the ConformancePackNames array of strings, each with
    a character limit of 256 characters for the conformance pack name."""


class ConformancePackComplianceScoresFiltersDict(TypedDict):
    conformance_pack_names: list[str]
