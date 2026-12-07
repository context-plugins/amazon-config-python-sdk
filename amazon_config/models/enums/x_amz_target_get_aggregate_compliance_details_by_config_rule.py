from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAggregateComplianceDetailsByConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_GET_AGGREGATE_COMPLIANCE_DETAILS_BY_CONFIG_RULE = "StarlingDoveService.GetAggregateComplianceDetailsByConfigRule"

    __str__ = str.__str__


XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetGetAggregateComplianceDetailsByConfigRule | str,
    open_enum_validator(XAmzTargetGetAggregateComplianceDetailsByConfigRule),
]
