from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigurationRecorderStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDER_STATUS = "StarlingDoveService.DescribeConfigurationRecorderStatus"

    __str__ = str.__str__


XAmzTargetDescribeConfigurationRecorderStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigurationRecorderStatus | str,
    open_enum_validator(XAmzTargetDescribeConfigurationRecorderStatus),
]
