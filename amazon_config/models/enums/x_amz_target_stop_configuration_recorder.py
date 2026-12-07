from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_STOP_CONFIGURATION_RECORDER = "StarlingDoveService.StopConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetStopConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetStopConfigurationRecorder | str, open_enum_validator(XAmzTargetStopConfigurationRecorder)
]
