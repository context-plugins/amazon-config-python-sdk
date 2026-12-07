from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class AggregateResourceIdentifier(SdkBaseModel):
    source_account_id: str = Field(alias="SourceAccountId")
    """The 12-digit account ID of the source account."""

    source_region: str = Field(alias="SourceRegion")
    """The source region where data is aggregated."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the Amazon Web Services resource."""

    resource_type: ResourceTypeOrStr = Field(alias="ResourceType")
    """The type of the Amazon Web Services resource."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of the Amazon Web Services resource."""


class AggregateResourceIdentifierDict(TypedDict):
    source_account_id: str
    source_region: str
    resource_id: str
    resource_type: ResourceTypeOrStr
    resource_name: NotRequired[str]
