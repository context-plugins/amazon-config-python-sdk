from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAggregationAuthorization(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_AGGREGATION_AUTHORIZATION = "StarlingDoveService.DeleteAggregationAuthorization"

    __str__ = str.__str__


XAmzTargetDeleteAggregationAuthorizationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAggregationAuthorization | str, open_enum_validator(XAmzTargetDeleteAggregationAuthorization)
]
