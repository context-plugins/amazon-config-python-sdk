from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOrganizationConfigRuleDetailedStatus(str, Enum):
    STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFIG_RULE_DETAILED_STATUS = "StarlingDoveService.GetOrganizationConfigRuleDetailedStatus"

    __str__ = str.__str__


XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetOrganizationConfigRuleDetailedStatus | str,
    open_enum_validator(XAmzTargetGetOrganizationConfigRuleDetailedStatus),
]
