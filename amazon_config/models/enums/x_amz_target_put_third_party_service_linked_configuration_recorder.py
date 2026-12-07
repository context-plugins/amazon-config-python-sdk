from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorder(str, Enum):
    STARLING_DOVE_SERVICE_PUT_THIRD_PARTY_SERVICE_LINKED_CONFIGURATION_RECORDER = "StarlingDoveService.PutThirdPartyServiceLinkedConfigurationRecorder"

    __str__ = str.__str__


XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr: TypeAlias = Annotated[
    XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorder | str,
    open_enum_validator(XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorder),
]
