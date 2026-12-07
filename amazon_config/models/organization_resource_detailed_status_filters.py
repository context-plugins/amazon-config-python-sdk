from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_xlhgkz import StatusVariantXlhgkzOrStr


class OrganizationResourceDetailedStatusFilters(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit account ID of the member account within an organization."""

    status: Optional[StatusVariantXlhgkzOrStr] = Field(default=UNSET, alias="Status")
    """Indicates deployment status for conformance pack in a member account. When management account calls
    PutOrganizationConformancePack action for the first time, conformance pack status is created in the member account.
    When management account calls PutOrganizationConformancePack action for the second time, conformance pack status is
    updated in the member account. Conformance pack status is deleted when the management account deletes
    OrganizationConformancePack and disables service access for config-multiaccountsetup.amazonaws.com. Config sets the
    state of the conformance pack to: CREATE_SUCCESSFU"""


class OrganizationResourceDetailedStatusFiltersDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusVariantXlhgkzOrStr]
