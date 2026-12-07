from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAggregateDiscoveredResources(str, Enum):
    STARLING_DOVE_SERVICE_LIST_AGGREGATE_DISCOVERED_RESOURCES = "StarlingDoveService.ListAggregateDiscoveredResources"

    __str__ = str.__str__


XAmzTargetListAggregateDiscoveredResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListAggregateDiscoveredResources | str, open_enum_validator(XAmzTargetListAggregateDiscoveredResources)
]
