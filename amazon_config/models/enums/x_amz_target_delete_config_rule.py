from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_CONFIG_RULE = "StarlingDoveService.DeleteConfigRule"

    __str__ = str.__str__


XAmzTargetDeleteConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConfigRule | str, open_enum_validator(XAmzTargetDeleteConfigRule)
]
