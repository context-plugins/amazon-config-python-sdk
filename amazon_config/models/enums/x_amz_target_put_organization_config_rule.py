from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutOrganizationConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFIG_RULE = "StarlingDoveService.PutOrganizationConfigRule"

    __str__ = str.__str__


XAmzTargetPutOrganizationConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetPutOrganizationConfigRule | str, open_enum_validator(XAmzTargetPutOrganizationConfigRule)
]
