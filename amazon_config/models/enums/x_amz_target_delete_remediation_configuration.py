from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRemediationConfiguration(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_REMEDIATION_CONFIGURATION = "StarlingDoveService.DeleteRemediationConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteRemediationConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRemediationConfiguration | str, open_enum_validator(XAmzTargetDeleteRemediationConfiguration)
]
