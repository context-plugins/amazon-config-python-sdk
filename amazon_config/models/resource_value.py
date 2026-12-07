from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceValue(SdkBaseModel):
    value: Literal["RESOURCE_ID"] = Field(default="RESOURCE_ID", alias="Value")
    """The value is a resource ID."""


class ResourceValueDict(TypedDict):
    value: Literal["RESOURCE_ID"]
