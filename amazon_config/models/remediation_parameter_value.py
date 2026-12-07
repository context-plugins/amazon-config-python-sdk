from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_value import ResourceValue, ResourceValueDict
from .static_value import StaticValue, StaticValueDict


class RemediationParameterValue(SdkBaseModel):
    resource_value: Optional[ResourceValue] = Field(default=UNSET, alias="ResourceValue")
    static_value: Optional[StaticValue] = Field(default=UNSET, alias="StaticValue")


class RemediationParameterValueDict(TypedDict):
    resource_value: NotRequired[ResourceValueDict]
    static_value: NotRequired[StaticValueDict]
