from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComplianceDetailsByConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_CONFIG_RULE = "StarlingDoveService.GetComplianceDetailsByConfigRule"

    __str__ = str.__str__


XAmzTargetGetComplianceDetailsByConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetGetComplianceDetailsByConfigRule | str, open_enum_validator(XAmzTargetGetComplianceDetailsByConfigRule)
]
