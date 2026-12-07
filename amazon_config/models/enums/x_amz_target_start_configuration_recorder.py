from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_START_CONFIGURATION_RECORDER = "StarlingDoveService.StartConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetStartConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetStartConfigurationRecorder | str, open_enum_validator(XAmzTargetStartConfigurationRecorder)
]
