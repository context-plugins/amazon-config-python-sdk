from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeOrganizationConfigRules(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULES = "StarlingDoveService.DescribeOrganizationConfigRules"

    __str__ = str.__str__


XAmzTargetDescribeOrganizationConfigRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeOrganizationConfigRules | str, open_enum_validator(XAmzTargetDescribeOrganizationConfigRules)
]
