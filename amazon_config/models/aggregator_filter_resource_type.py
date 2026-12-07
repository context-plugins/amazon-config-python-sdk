from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class AggregatorFilterResourceType(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of resource type filter to apply. INCLUDE specifies that the list of resource types in the Value field
    will be aggregated and no other resource types will be filtered."""

    value: Optional[list[str]] = Field(default=UNSET, alias="Value")
    """Comma-separate list of resource types to filter your aggregated configuration recorders."""


class AggregatorFilterResourceTypeDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    value: NotRequired[list[str]]
