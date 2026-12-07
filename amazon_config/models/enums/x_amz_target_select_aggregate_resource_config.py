from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSelectAggregateResourceConfig(str, Enum):
    STARLING_DOVE_SERVICE_SELECT_AGGREGATE_RESOURCE_CONFIG = "StarlingDoveService.SelectAggregateResourceConfig"

    __str__ = str.__str__


XAmzTargetSelectAggregateResourceConfigOrStr: TypeAlias = Annotated[
    XAmzTargetSelectAggregateResourceConfig | str, open_enum_validator(XAmzTargetSelectAggregateResourceConfig)
]
