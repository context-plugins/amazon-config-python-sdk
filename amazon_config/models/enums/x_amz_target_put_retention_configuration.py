from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRetentionConfiguration(str, Enum):
    STARLING_DOVE_SERVICE_PUT_RETENTION_CONFIGURATION = "StarlingDoveService.PutRetentionConfiguration"

    __str__ = str.__str__


XAmzTargetPutRetentionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutRetentionConfiguration | str, open_enum_validator(XAmzTargetPutRetentionConfiguration)
]
