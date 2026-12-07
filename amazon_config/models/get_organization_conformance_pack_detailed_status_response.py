from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_conformance_pack_detailed_status import (
    OrganizationConformancePackDetailedStatus,
    OrganizationConformancePackDetailedStatusDict,
)


class GetOrganizationConformancePackDetailedStatusResponse(SdkBaseModel):
    organization_conformance_pack_detailed_statuses: Optional[list[OrganizationConformancePackDetailedStatus]] = Field(
        default=UNSET, alias="OrganizationConformancePackDetailedStatuses"
    )
    """A list of OrganizationConformancePackDetailedStatus objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetOrganizationConformancePackDetailedStatusResponseDict(TypedDict):
    organization_conformance_pack_detailed_statuses: NotRequired[list[OrganizationConformancePackDetailedStatusDict]]
    next_token: NotRequired[str]
