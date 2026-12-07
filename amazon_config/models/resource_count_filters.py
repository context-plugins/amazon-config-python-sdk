from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class ResourceCountFilters(SdkBaseModel):
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of the Amazon Web Services resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit ID of the account."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The region where the account is located."""


class ResourceCountFiltersDict(TypedDict):
    resource_type: NotRequired[ResourceTypeOrStr]
    account_id: NotRequired[str]
    region: NotRequired[str]
