from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRemediationExceptions(str, Enum):
    STARLING_DOVE_SERVICE_PUT_REMEDIATION_EXCEPTIONS = "StarlingDoveService.PutRemediationExceptions"

    __str__ = str.__str__


XAmzTargetPutRemediationExceptionsOrStr: TypeAlias = Annotated[
    XAmzTargetPutRemediationExceptions | str, open_enum_validator(XAmzTargetPutRemediationExceptions)
]
