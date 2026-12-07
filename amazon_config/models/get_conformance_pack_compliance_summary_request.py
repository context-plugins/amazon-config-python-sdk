from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetConformancePackComplianceSummaryRequest(SdkBaseModel):
    conformance_pack_names: list[str] = Field(alias="ConformancePackNames")
    """Names of conformance packs."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of conformance packs returned on each page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetConformancePackComplianceSummaryRequestDict(TypedDict):
    conformance_pack_names: list[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
