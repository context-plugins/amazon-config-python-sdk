from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingFrequencyRecordingMode(str, Enum):
    """The default recording frequency that Config uses to record configuration changes. Daily recording cannot be
    specified for the following resource types: AWS::Config::ResourceCompliance AWS::Config::ConformancePackCompliance
    AWS::Config::ConfigurationRecorder For the allSupported (ALL_SUPPORTED_RESOURCE_TYPES) recording strategy, these
    resource types will be set to Continuous recording."""

    CONTINUOUS = "CONTINUOUS"
    DAILY = "DAILY"

    __str__ = str.__str__


RecordingFrequencyRecordingModeOrStr: TypeAlias = Annotated[
    RecordingFrequencyRecordingMode | str, open_enum_validator(RecordingFrequencyRecordingMode)
]
