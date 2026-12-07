from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldInfo(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the field."""


class FieldInfoDict(TypedDict):
    name: NotRequired[str]
