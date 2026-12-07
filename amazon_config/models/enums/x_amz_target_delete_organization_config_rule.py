from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteOrganizationConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFIG_RULE = "StarlingDoveService.DeleteOrganizationConfigRule"

    __str__ = str.__str__


XAmzTargetDeleteOrganizationConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteOrganizationConfigRule | str, open_enum_validator(XAmzTargetDeleteOrganizationConfigRule)
]
