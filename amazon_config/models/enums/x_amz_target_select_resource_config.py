from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSelectResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_SELECT_RESOURCE_CONFIG = "StarlingDoveService.SelectResourceConfig"

    __str__ = str.__str__


XAmzTargetSelectResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetSelectResourceConfig | str, open_enum_validator(XAmzTargetSelectResourceConfig)
]
