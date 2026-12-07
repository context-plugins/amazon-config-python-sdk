from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_detail import ConformancePackDetail, ConformancePackDetailDict


class DescribeConformancePacksResponse(SdkBaseModel):
    conformance_pack_details: Optional[list[ConformancePackDetail]] = Field(
        default=UNSET, alias="ConformancePackDetails"
    )
    """Returns a list of ConformancePackDetail objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeConformancePacksResponseDict(TypedDict):
    conformance_pack_details: NotRequired[list[ConformancePackDetailDict]]
    next_token: NotRequired[str]
