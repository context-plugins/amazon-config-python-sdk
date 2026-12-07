from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteStoredQuery(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_STORED_QUERY = "StarlingDoveService.DeleteStoredQuery"

    __str__ = str.__str__


XAmzTargetDeleteStoredQueryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteStoredQuery | str, open_enum_validator(XAmzTargetDeleteStoredQuery)
]
