from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutStoredQuery(str, Enum):
    STARLING_DOVE_SERVICE_PUT_STORED_QUERY = "StarlingDoveService.PutStoredQuery"

    __str__ = str.__str__


XAmzTargetPutStoredQueryOrStr: TypeAlias = Annotated[
    XAmzTargetPutStoredQuery | str, open_enum_validator(XAmzTargetPutStoredQuery)
]
