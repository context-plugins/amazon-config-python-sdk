from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_resource_detailed_status_filters import (
    OrganizationResourceDetailedStatusFilters,
    OrganizationResourceDetailedStatusFiltersDict,
)


class GetOrganizationConformancePackDetailedStatusRequest(SdkBaseModel):
    organization_conformance_pack_name: str = Field(alias="OrganizationConformancePackName")
    """The name of organization conformance pack for which you want status details for member accounts."""

    filters: Optional[OrganizationResourceDetailedStatusFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of OrganizationConformancePackDetailedStatuses returned on each page. If you do not specify a
    number, Config uses the default. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetOrganizationConformancePackDetailedStatusRequestDict(TypedDict):
    organization_conformance_pack_name: str
    filters: NotRequired[OrganizationResourceDetailedStatusFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
