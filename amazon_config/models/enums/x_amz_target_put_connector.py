from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutConnector(str, Enum):
    STARLING_DOVE_SERVICE_PUT_CONNECTOR = "StarlingDoveService.PutConnector"

    __str__ = str.__str__


XAmzTargetPutConnectorOrStr: TypeAlias = Annotated[
    XAmzTargetPutConnector | str, open_enum_validator(XAmzTargetPutConnector)
]
