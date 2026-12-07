from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteServiceLinkedConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_SERVICE_LINKED_CONFIGURATION_RECORDER = "StarlingDoveService.DeleteServiceLinkedConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteServiceLinkedConfigurationRecorder | str,
    open_enum_validator(XAmzTargetDeleteServiceLinkedConfigurationRecorder),
]
