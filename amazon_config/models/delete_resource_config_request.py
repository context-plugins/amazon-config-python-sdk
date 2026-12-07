from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteResourceConfigRequest(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The type of the resource."""

    resource_id: str = Field(alias="ResourceId")
    """Unique identifier of the resource."""


class DeleteResourceConfigRequestDict(TypedDict):
    resource_type: str
    resource_id: str
