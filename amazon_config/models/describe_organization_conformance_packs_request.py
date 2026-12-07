from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeOrganizationConformancePacksRequest(SdkBaseModel):
    organization_conformance_pack_names: Optional[list[str]] = Field(
        default=UNSET, alias="OrganizationConformancePackNames"
    )
    """The name that you assign to an organization conformance pack."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of organization config packs returned on each page. If you do no specify a number, Config uses
    the default. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConformancePacksRequestDict(TypedDict):
    organization_conformance_pack_names: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
