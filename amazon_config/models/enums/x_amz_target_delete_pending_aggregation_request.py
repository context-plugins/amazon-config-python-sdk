from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePendingAggregationRequest(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_PENDING_AGGREGATION_REQUEST = "StarlingDoveService.DeletePendingAggregationRequest"

    __str__ = str.__str__


XAmzTargetDeletePendingAggregationRequestOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePendingAggregationRequest | str, open_enum_validator(XAmzTargetDeletePendingAggregationRequest)
]
