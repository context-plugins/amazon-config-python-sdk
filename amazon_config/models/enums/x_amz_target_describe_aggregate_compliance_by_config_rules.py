from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAggregateComplianceByConfigRules(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFIG_RULES = "StarlingDoveService.DescribeAggregateComplianceByConfigRules"

    __str__ = str.__str__


XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAggregateComplianceByConfigRules | str,
    open_enum_validator(XAmzTargetDescribeAggregateComplianceByConfigRules),
]
