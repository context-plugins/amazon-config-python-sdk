from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeOrganizationConfigRuleStatuses(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULE_STATUSES = "StarlingDoveService.DescribeOrganizationConfigRuleStatuses"

    __str__ = str.__str__


XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeOrganizationConfigRuleStatuses | str,
    open_enum_validator(XAmzTargetDescribeOrganizationConfigRuleStatuses),
]
