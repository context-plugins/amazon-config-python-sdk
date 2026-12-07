from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    STARLING_DOVE_SERVICE_BATCH_GET_AGGREGATE_RESOURCE_CONFIG = "StarlingDoveService.BatchGetAggregateResourceConfig"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
