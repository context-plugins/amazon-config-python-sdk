from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutServiceLinkedConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_PUT_SERVICE_LINKED_CONFIGURATION_RECORDER = "StarlingDoveService.PutServiceLinkedConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetPutServiceLinkedConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetPutServiceLinkedConfigurationRecorder | str,
    open_enum_validator(XAmzTargetPutServiceLinkedConfigurationRecorder),
]
