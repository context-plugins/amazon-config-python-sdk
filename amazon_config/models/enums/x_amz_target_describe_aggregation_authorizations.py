from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAggregationAuthorizations(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATION_AUTHORIZATIONS = "StarlingDoveService.DescribeAggregationAuthorizations"

    __str__ = str.__str__


XAmzTargetDescribeAggregationAuthorizationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAggregationAuthorizations | str, open_enum_validator(XAmzTargetDescribeAggregationAuthorizations)
]
