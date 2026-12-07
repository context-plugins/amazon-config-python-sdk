from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRemediationConfigurations(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_CONFIGURATIONS = "StarlingDoveService.DescribeRemediationConfigurations"

    __str__ = str.__str__


XAmzTargetDescribeRemediationConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRemediationConfigurations | str, open_enum_validator(XAmzTargetDescribeRemediationConfigurations)
]
