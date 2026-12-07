from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more
    specific tag values."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category
    (key)."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
