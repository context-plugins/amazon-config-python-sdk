from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutConfigurationAggregator(str, Enum):
    STARLING_DOVE_SERVICE_PUT_CONFIGURATION_AGGREGATOR = "StarlingDoveService.PutConfigurationAggregator"

    __str__ = str.__str__


XAmzTargetPutConfigurationAggregatorOrStr: TypeAlias = Annotated[
    XAmzTargetPutConfigurationAggregator | str, open_enum_validator(XAmzTargetPutConfigurationAggregator)
]
