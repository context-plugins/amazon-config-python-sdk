from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutConformancePack(str, Enum):
    STARLING_DOVE_SERVICE_PUT_CONFORMANCE_PACK = "StarlingDoveService.PutConformancePack"

    __str__ = str.__str__


XAmzTargetPutConformancePackOrStr: TypeAlias = Annotated[
    XAmzTargetPutConformancePack | str, open_enum_validator(XAmzTargetPutConformancePack)
]
