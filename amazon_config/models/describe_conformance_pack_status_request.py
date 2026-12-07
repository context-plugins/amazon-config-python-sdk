from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConformancePackStatusRequest(SdkBaseModel):
    conformance_pack_names: Optional[list[str]] = Field(default=UNSET, alias="ConformancePackNames")
    """Comma-separated list of conformance pack names."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of conformance packs status returned on each page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeConformancePackStatusRequestDict(TypedDict):
    conformance_pack_names: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
