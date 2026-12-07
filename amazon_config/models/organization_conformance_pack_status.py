from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class OrganizationConformancePackStatus(SdkBaseModel):
    organization_conformance_pack_name: str = Field(alias="OrganizationConformancePackName")
    """The name that you assign to organization conformance pack."""

    status: StatusOrStr = Field(alias="Status")
    """Indicates deployment status of an organization conformance pack. When management account calls
    PutOrganizationConformancePack for the first time, conformance pack status is created in all the member accounts.
    When management account calls PutOrganizationConformancePack for the second time, conformance pack status is updated
    in all the member accounts. Additionally, conformance pack status is updated when one or more member accounts join
    or leave an organization. Conformance pack status is deleted when the management account deletes
    OrganizationConformancePack in all the member accounts and dis"""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """An error code that is returned when organization conformance pack creation or deletion has failed in a member
    account."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message indicating that organization conformance pack creation or deletion failed due to an error."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The timestamp of the last update."""


class OrganizationConformancePackStatusDict(TypedDict):
    organization_conformance_pack_name: str
    status: StatusOrStr
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
