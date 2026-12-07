from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.use_only import UseOnlyOrStr


class RecordingStrategy(SdkBaseModel):
    use_only: Optional[UseOnlyOrStr] = Field(default=UNSET, alias="useOnly")
    """The recording strategy for the configuration recorder. If you set this option to ALL_SUPPORTED_RESOURCE_TYPES,
    Config records configuration changes for all supported resource types, excluding the global IAM resource types. You
    also must set the allSupported field of RecordingGroup to true. When Config adds support for a new resource type,
    Config automatically starts recording resources of that type. For a list of supported resource types, see Supported
    Resource Types in the Config developer guide. If you set this option to INCLUSION_BY_RESOURCE_TYPES, Config records
    configuration changes for o"""


class RecordingStrategyDict(TypedDict):
    use_only: NotRequired[UseOnlyOrStr]
