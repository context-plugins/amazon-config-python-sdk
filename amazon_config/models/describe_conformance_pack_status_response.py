from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_status_detail import ConformancePackStatusDetail, ConformancePackStatusDetailDict


class DescribeConformancePackStatusResponse(SdkBaseModel):
    conformance_pack_status_details: Optional[list[ConformancePackStatusDetail]] = Field(
        default=UNSET, alias="ConformancePackStatusDetails"
    )
    """A list of ConformancePackStatusDetail objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeConformancePackStatusResponseDict(TypedDict):
    conformance_pack_status_details: NotRequired[list[ConformancePackStatusDetailDict]]
    next_token: NotRequired[str]
