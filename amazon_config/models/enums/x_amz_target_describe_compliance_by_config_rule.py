from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeComplianceByConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_CONFIG_RULE = "StarlingDoveService.DescribeComplianceByConfigRule"

    __str__ = str.__str__


XAmzTargetDescribeComplianceByConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeComplianceByConfigRule | str, open_enum_validator(XAmzTargetDescribeComplianceByConfigRule)
]
