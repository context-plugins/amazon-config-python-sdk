from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRetentionConfiguration(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_RETENTION_CONFIGURATION = "StarlingDoveService.DeleteRetentionConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteRetentionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRetentionConfiguration | str, open_enum_validator(XAmzTargetDeleteRetentionConfiguration)
]
