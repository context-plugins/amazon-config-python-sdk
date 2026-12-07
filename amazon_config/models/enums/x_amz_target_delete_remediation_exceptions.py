from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRemediationExceptions(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_REMEDIATION_EXCEPTIONS = "StarlingDoveService.DeleteRemediationExceptions"

    __str__ = str.__str__


XAmzTargetDeleteRemediationExceptionsOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRemediationExceptions | str, open_enum_validator(XAmzTargetDeleteRemediationExceptions)
]
