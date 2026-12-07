from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListConnectors(str, Enum):
    STARLING_DOVE_SERVICE_LIST_CONNECTORS = "StarlingDoveService.ListConnectors"

    __str__ = str.__str__


XAmzTargetListConnectorsOrStr: TypeAlias = Annotated[
    XAmzTargetListConnectors | str, open_enum_validator(XAmzTargetListConnectors)
]
