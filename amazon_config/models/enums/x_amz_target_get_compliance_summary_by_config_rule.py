from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComplianceSummaryByConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_CONFIG_RULE = "StarlingDoveService.GetComplianceSummaryByConfigRule"

    __str__ = str.__str__


XAmzTargetGetComplianceSummaryByConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetGetComplianceSummaryByConfigRule | str, open_enum_validator(XAmzTargetGetComplianceSummaryByConfigRule)
]
