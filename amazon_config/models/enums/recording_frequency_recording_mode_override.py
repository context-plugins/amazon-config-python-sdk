from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingFrequencyRecordingModeOverride(str, Enum):
    """The recording frequency that will be applied to all the resource types specified in the override. Continuous
    recording allows you to record configuration changes continuously whenever a change occurs. Daily recording allows
    you to receive a configuration item (CI) representing the most recent state of your resources over the last 24-hour
    period, only if it’s different from the previous CI recorded. Firewall Manager depends on continuous recording to
    monitor your resources. If you are using Firewall Manager, it is recommended that you set the recording frequency to
    Continuous."""

    CONTINUOUS = "CONTINUOUS"
    DAILY = "DAILY"

    __str__ = str.__str__


RecordingFrequencyRecordingModeOverrideOrStr: TypeAlias = Annotated[
    RecordingFrequencyRecordingModeOverride | str, open_enum_validator(RecordingFrequencyRecordingModeOverride)
]
