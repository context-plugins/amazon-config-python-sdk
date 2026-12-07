from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRetentionConfigurations(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_RETENTION_CONFIGURATIONS = "StarlingDoveService.DescribeRetentionConfigurations"

    __str__ = str.__str__


XAmzTargetDescribeRetentionConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRetentionConfigurations | str, open_enum_validator(XAmzTargetDescribeRetentionConfigurations)
]
