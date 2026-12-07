from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StaticValue(SdkBaseModel):
    values: list[str] = Field(alias="Values")
    """A list of values. For example, the ARN of the assumed role."""


class StaticValueDict(TypedDict):
    values: list[str]
