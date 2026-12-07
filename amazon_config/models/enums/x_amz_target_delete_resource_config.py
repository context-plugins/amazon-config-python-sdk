from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_RESOURCE_CONFIG = "StarlingDoveService.DeleteResourceConfig"

    __str__ = str.__str__


XAmzTargetDeleteResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourceConfig | str, open_enum_validator(XAmzTargetDeleteResourceConfig)
]
