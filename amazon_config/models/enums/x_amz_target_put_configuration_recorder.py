from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_PUT_CONFIGURATION_RECORDER = "StarlingDoveService.PutConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetPutConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetPutConfigurationRecorder | str, open_enum_validator(XAmzTargetPutConfigurationRecorder)
]
