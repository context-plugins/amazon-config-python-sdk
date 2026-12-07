from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAggregationAuthorization(str, Enum):
    STARLING_DOVE_SERVICE_PUT_AGGREGATION_AUTHORIZATION = "StarlingDoveService.PutAggregationAuthorization"

    __str__ = str.__str__


XAmzTargetPutAggregationAuthorizationOrStr: TypeAlias = Annotated[
    XAmzTargetPutAggregationAuthorization | str, open_enum_validator(XAmzTargetPutAggregationAuthorization)
]
