from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePendingAggregationRequests(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_PENDING_AGGREGATION_REQUESTS = "StarlingDoveService.DescribePendingAggregationRequests"

    __str__ = str.__str__


XAmzTargetDescribePendingAggregationRequestsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePendingAggregationRequests | str,
    open_enum_validator(XAmzTargetDescribePendingAggregationRequests),
]
