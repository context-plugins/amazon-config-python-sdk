from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recording_frequency_recording_mode import RecordingFrequencyRecordingModeOrStr
from .recording_mode_override import RecordingModeOverride, RecordingModeOverrideDict


class RecordingMode(SdkBaseModel):
    recording_frequency: RecordingFrequencyRecordingModeOrStr = Field(alias="recordingFrequency")
    """The default recording frequency that Config uses to record configuration changes. Daily recording cannot be
    specified for the following resource types: AWS::Config::ResourceCompliance AWS::Config::ConformancePackCompliance
    AWS::Config::ConfigurationRecorder For the allSupported (ALL_SUPPORTED_RESOURCE_TYPES) recording strategy, these
    resource types will be set to Continuous recording."""

    recording_mode_overrides: Optional[list[RecordingModeOverride]] = Field(
        default=UNSET, alias="recordingModeOverrides"
    )
    """An array of recordingModeOverride objects for you to specify your overrides for the recording mode. The
    recordingModeOverride object in the recordingModeOverrides array consists of three fields: a description, the new
    recordingFrequency, and an array of resourceTypes to override."""


class RecordingModeDict(TypedDict):
    recording_frequency: RecordingFrequencyRecordingModeOrStr
    recording_mode_overrides: NotRequired[list[RecordingModeOverrideDict]]
