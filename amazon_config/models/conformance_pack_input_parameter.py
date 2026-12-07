from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConformancePackInputParameter(SdkBaseModel):
    parameter_name: str = Field(alias="ParameterName")
    """One part of a key-value pair."""

    parameter_value: str = Field(alias="ParameterValue")
    """Another part of the key-value pair."""


class ConformancePackInputParameterDict(TypedDict):
    parameter_name: str
    parameter_value: str
