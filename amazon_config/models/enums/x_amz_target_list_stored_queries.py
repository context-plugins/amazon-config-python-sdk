from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStoredQueries(str, Enum):
    STARLING_DOVE_SERVICE_LIST_STORED_QUERIES = "StarlingDoveService.ListStoredQueries"

    __str__ = str.__str__


XAmzTargetListStoredQueriesOrStr: TypeAlias = Annotated[
    XAmzTargetListStoredQueries | str, open_enum_validator(XAmzTargetListStoredQueries)
]
