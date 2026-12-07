from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConfigurationAggregator(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_CONFIGURATION_AGGREGATOR = "StarlingDoveService.DeleteConfigurationAggregator"

    __str__ = str.__str__


XAmzTargetDeleteConfigurationAggregatorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConfigurationAggregator | str, open_enum_validator(XAmzTargetDeleteConfigurationAggregator)
]
