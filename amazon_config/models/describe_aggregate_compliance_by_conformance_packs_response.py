from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_compliance_by_conformance_pack import (
    AggregateComplianceByConformancePack,
    AggregateComplianceByConformancePackDict,
)


class DescribeAggregateComplianceByConformancePacksResponse(SdkBaseModel):
    aggregate_compliance_by_conformance_packs: Optional[list[AggregateComplianceByConformancePack]] = Field(
        default=UNSET, alias="AggregateComplianceByConformancePacks"
    )
    """Returns the AggregateComplianceByConformancePack object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregateComplianceByConformancePacksResponseDict(TypedDict):
    aggregate_compliance_by_conformance_packs: NotRequired[list[AggregateComplianceByConformancePackDict]]
    next_token: NotRequired[str]
