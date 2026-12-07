from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAggregateConfigRuleComplianceSummary(str, Enum):
    STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFIG_RULE_COMPLIANCE_SUMMARY = "StarlingDoveService.GetAggregateConfigRuleComplianceSummary"

    __str__ = str.__str__


XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetGetAggregateConfigRuleComplianceSummary | str,
    open_enum_validator(XAmzTargetGetAggregateConfigRuleComplianceSummary),
]
