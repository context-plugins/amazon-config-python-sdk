from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeComplianceByResource(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_RESOURCE = "StarlingDoveService.DescribeComplianceByResource"

    __str__ = str.__str__


XAmzTargetDescribeComplianceByResourceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeComplianceByResource | str, open_enum_validator(XAmzTargetDescribeComplianceByResource)
]
