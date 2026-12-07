from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_BATCH_GET_RESOURCE_CONFIG = "StarlingDoveService.BatchGetResourceConfig"

    __str__ = str.__str__


XAmzTargetBatchGetResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetResourceConfig | str, open_enum_validator(XAmzTargetBatchGetResourceConfig)
]
