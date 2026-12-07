from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAggregateDiscoveredResourceCounts(str, Enum):
    STARLING_DOVE_SERVICE_GET_AGGREGATE_DISCOVERED_RESOURCE_COUNTS = "StarlingDoveService.GetAggregateDiscoveredResourceCounts"

    __str__ = str.__str__


XAmzTargetGetAggregateDiscoveredResourceCountsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAggregateDiscoveredResourceCounts | str,
    open_enum_validator(XAmzTargetGetAggregateDiscoveredResourceCounts),
]
