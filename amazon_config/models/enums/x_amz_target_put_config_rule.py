from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutConfigRule(str, Enum):
    STARLING_DOVE_SERVICE_PUT_CONFIG_RULE = "StarlingDoveService.PutConfigRule"

    __str__ = str.__str__


XAmzTargetPutConfigRuleOrStr: TypeAlias = Annotated[
    XAmzTargetPutConfigRule | str, open_enum_validator(XAmzTargetPutConfigRule)
]
