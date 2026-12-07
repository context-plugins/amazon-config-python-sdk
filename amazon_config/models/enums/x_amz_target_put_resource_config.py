from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_PUT_RESOURCE_CONFIG = "StarlingDoveService.PutResourceConfig"

    __str__ = str.__str__


XAmzTargetPutResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourceConfig | str, open_enum_validator(XAmzTargetPutResourceConfig)
]
