from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDiscoveredResourceCounts(str, Enum):
    STARLING_DOVE_SERVICE_GET_DISCOVERED_RESOURCE_COUNTS = "StarlingDoveService.GetDiscoveredResourceCounts"

    __str__ = str.__str__


XAmzTargetGetDiscoveredResourceCountsOrStr: TypeAlias = Annotated[
    XAmzTargetGetDiscoveredResourceCounts | str, open_enum_validator(XAmzTargetGetDiscoveredResourceCounts)
]
