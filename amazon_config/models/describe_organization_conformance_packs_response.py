from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_conformance_pack import OrganizationConformancePack, OrganizationConformancePackDict


class DescribeOrganizationConformancePacksResponse(SdkBaseModel):
    organization_conformance_packs: Optional[list[OrganizationConformancePack]] = Field(
        default=UNSET, alias="OrganizationConformancePacks"
    )
    """Returns a list of OrganizationConformancePacks objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConformancePacksResponseDict(TypedDict):
    organization_conformance_packs: NotRequired[list[OrganizationConformancePackDict]]
    next_token: NotRequired[str]
