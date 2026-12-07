from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOrganizationCustomRulePolicy(str, Enum):
    STARLING_DOVE_SERVICE_GET_ORGANIZATION_CUSTOM_RULE_POLICY = "StarlingDoveService.GetOrganizationCustomRulePolicy"

    __str__ = str.__str__


XAmzTargetGetOrganizationCustomRulePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetOrganizationCustomRulePolicy | str, open_enum_validator(XAmzTargetGetOrganizationCustomRulePolicy)
]
