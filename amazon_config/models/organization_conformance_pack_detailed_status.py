from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_xlhgkz import StatusVariantXlhgkzOrStr


class OrganizationConformancePackDetailedStatus(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The 12-digit account ID of a member account."""

    conformance_pack_name: str = Field(alias="ConformancePackName")
    """The name of conformance pack deployed in the member account."""

    status: StatusVariantXlhgkzOrStr = Field(alias="Status")
    """Indicates deployment status for conformance pack in a member account. When management account calls
    PutOrganizationConformancePack action for the first time, conformance pack status is created in the member account.
    When management account calls PutOrganizationConformancePack action for the second time, conformance pack status is
    updated in the member account. Conformance pack status is deleted when the management account deletes
    OrganizationConformancePack and disables service access for config-multiaccountsetup.amazonaws.com. Config sets the
    state of the conformance pack to: CREATE_SUCCESSFU"""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """An error code that is returned when conformance pack creation or deletion failed in the member account."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message indicating that conformance pack account creation or deletion has failed due to an error in the
    member account."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The timestamp of the last status update."""


class OrganizationConformancePackDetailedStatusDict(TypedDict):
    account_id: str
    conformance_pack_name: str
    status: StatusVariantXlhgkzOrStr
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
