from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemediationExceptionResourceKey(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of a resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource (for example., sg-xxxxxx)."""


class RemediationExceptionResourceKeyDict(TypedDict):
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
