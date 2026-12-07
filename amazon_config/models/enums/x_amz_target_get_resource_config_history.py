from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourceConfigHistory(str, Enum):
    STARLING_DOVE_SERVICE_GET_RESOURCE_CONFIG_HISTORY = "StarlingDoveService.GetResourceConfigHistory"

    __str__ = str.__str__


XAmzTargetGetResourceConfigHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourceConfigHistory | str, open_enum_validator(XAmzTargetGetResourceConfigHistory)
]
