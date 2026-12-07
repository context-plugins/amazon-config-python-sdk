from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStoredQuery(str, Enum):
    STARLING_DOVE_SERVICE_GET_STORED_QUERY = "StarlingDoveService.GetStoredQuery"

    __str__ = str.__str__


XAmzTargetGetStoredQueryOrStr: TypeAlias = Annotated[
    XAmzTargetGetStoredQuery | str, open_enum_validator(XAmzTargetGetStoredQuery)
]
