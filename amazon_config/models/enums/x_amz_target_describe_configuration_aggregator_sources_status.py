from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigurationAggregatorSourcesStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATOR_SOURCES_STATUS = "StarlingDoveService.DescribeConfigurationAggregatorSourcesStatus"

    __str__ = str.__str__


XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigurationAggregatorSourcesStatus | str,
    open_enum_validator(XAmzTargetDescribeConfigurationAggregatorSourcesStatus),
]
