from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    STARLING_DOVE_SERVICE_LIST_TAGS_FOR_RESOURCE = "StarlingDoveService.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
