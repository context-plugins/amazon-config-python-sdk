from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetConnector(str, Enum):
    STARLING_DOVE_SERVICE_GET_CONNECTOR = "StarlingDoveService.GetConnector"

    __str__ = str.__str__


XAmzTargetGetConnectorOrStr: TypeAlias = Annotated[
    XAmzTargetGetConnector | str, open_enum_validator(XAmzTargetGetConnector)
]
