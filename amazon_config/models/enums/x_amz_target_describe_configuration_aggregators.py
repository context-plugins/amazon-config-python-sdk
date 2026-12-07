from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigurationAggregators(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATORS = "StarlingDoveService.DescribeConfigurationAggregators"

    __str__ = str.__str__


XAmzTargetDescribeConfigurationAggregatorsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigurationAggregators | str, open_enum_validator(XAmzTargetDescribeConfigurationAggregators)
]
