from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigurationRecorders(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDERS = "StarlingDoveService.DescribeConfigurationRecorders"

    __str__ = str.__str__


XAmzTargetDescribeConfigurationRecordersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigurationRecorders | str, open_enum_validator(XAmzTargetDescribeConfigurationRecorders)
]
