from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAggregateResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_GET_AGGREGATE_RESOURCE_CONFIG = "StarlingDoveService.GetAggregateResourceConfig"

    __str__ = str.__str__


XAmzTargetGetAggregateResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetGetAggregateResourceConfig | str, open_enum_validator(XAmzTargetGetAggregateResourceConfig)
]
