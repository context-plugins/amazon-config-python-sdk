from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRemediationConfigurations(str, Enum):
    STARLING_DOVE_SERVICE_PUT_REMEDIATION_CONFIGURATIONS = "StarlingDoveService.PutRemediationConfigurations"

    __str__ = str.__str__


XAmzTargetPutRemediationConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetPutRemediationConfigurations | str, open_enum_validator(XAmzTargetPutRemediationConfigurations)
]
