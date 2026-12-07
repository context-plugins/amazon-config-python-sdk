from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recording_frequency_recording_mode_override import RecordingFrequencyRecordingModeOverrideOrStr
from .enums.resource_type_variant_rnfxzq import ResourceTypeVariantRnfxzqOrStr


class RecordingModeOverride(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description that you provide for the override."""

    resource_types: list[ResourceTypeVariantRnfxzqOrStr] = Field(alias="resourceTypes")
    """A comma-separated list that specifies which resource types Config includes in the override. Daily recording
    cannot be specified for the following resource types: AWS::Config::ResourceCompliance
    AWS::Config::ConformancePackCompliance AWS::Config::ConfigurationRecorder"""

    recording_frequency: RecordingFrequencyRecordingModeOverrideOrStr = Field(alias="recordingFrequency")
    """The recording frequency that will be applied to all the resource types specified in the override. Continuous
    recording allows you to record configuration changes continuously whenever a change occurs. Daily recording allows
    you to receive a configuration item (CI) representing the most recent state of your resources over the last 24-hour
    period, only if it’s different from the previous CI recorded. Firewall Manager depends on continuous recording to
    monitor your resources. If you are using Firewall Manager, it is recommended that you set the recording frequency to
    Continuous."""


class RecordingModeOverrideDict(TypedDict):
    description: NotRequired[str]
    resource_types: list[ResourceTypeVariantRnfxzqOrStr]
    recording_frequency: RecordingFrequencyRecordingModeOverrideOrStr
