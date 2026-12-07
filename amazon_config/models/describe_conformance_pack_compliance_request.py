from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_compliance_filters import ConformancePackComplianceFilters, ConformancePackComplianceFiltersDict


class DescribeConformancePackComplianceRequest(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    filters: Optional[ConformancePackComplianceFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of Config rules within a conformance pack are returned on each page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeConformancePackComplianceRequestDict(TypedDict):
    conformance_pack_name: str
    filters: NotRequired[ConformancePackComplianceFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
