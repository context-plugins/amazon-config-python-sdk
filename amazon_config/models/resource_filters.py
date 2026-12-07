from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceFilters(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit source account ID."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of the resource."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The source region."""


class ResourceFiltersDict(TypedDict):
    account_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    region: NotRequired[str]
