from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingFrequency(str, Enum):
    """The recording frequency that Config uses to record configuration changes for the resource. This field only
    appears in the API response when DAILY recording is enabled for a resource type. If this field is not present,
    CONTINUOUS recording is enabled for that resource type. For more information on daily recording and continuous
    recording, see Recording Frequency in the Config Developer Guide."""

    CONTINUOUS = "CONTINUOUS"
    DAILY = "DAILY"

    __str__ = str.__str__


RecordingFrequencyOrStr: TypeAlias = Annotated[RecordingFrequency | str, open_enum_validator(RecordingFrequency)]
