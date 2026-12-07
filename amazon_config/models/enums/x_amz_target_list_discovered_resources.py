from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDiscoveredResources(str, Enum):
    STARLING_DOVE_SERVICE_LIST_DISCOVERED_RESOURCES = "StarlingDoveService.ListDiscoveredResources"

    __str__ = str.__str__


XAmzTargetListDiscoveredResourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListDiscoveredResources | str, open_enum_validator(XAmzTargetListDiscoveredResources)
]
