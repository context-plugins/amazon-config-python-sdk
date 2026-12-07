from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_conformance_pack_status import (
    OrganizationConformancePackStatus,
    OrganizationConformancePackStatusDict,
)


class DescribeOrganizationConformancePackStatusesResponse(SdkBaseModel):
    organization_conformance_pack_statuses: Optional[list[OrganizationConformancePackStatus]] = Field(
        default=UNSET, alias="OrganizationConformancePackStatuses"
    )
    """A list of OrganizationConformancePackStatus objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConformancePackStatusesResponseDict(TypedDict):
    organization_conformance_pack_statuses: NotRequired[list[OrganizationConformancePackStatusDict]]
    next_token: NotRequired[str]
