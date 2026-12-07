from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCustomRulePolicy(str, Enum):
    STARLING_DOVE_SERVICE_GET_CUSTOM_RULE_POLICY = "StarlingDoveService.GetCustomRulePolicy"

    __str__ = str.__str__


XAmzTargetGetCustomRulePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetCustomRulePolicy | str, open_enum_validator(XAmzTargetGetCustomRulePolicy)
]
