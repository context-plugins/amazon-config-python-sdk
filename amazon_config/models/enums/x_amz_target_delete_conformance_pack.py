from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConformancePack(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_CONFORMANCE_PACK = "StarlingDoveService.DeleteConformancePack"

    __str__ = str.__str__


XAmzTargetDeleteConformancePackOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConformancePack | str, open_enum_validator(XAmzTargetDeleteConformancePack)
]
