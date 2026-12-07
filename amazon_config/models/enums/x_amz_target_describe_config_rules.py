from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigRules(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULES = "StarlingDoveService.DescribeConfigRules"

    __str__ = str.__str__


XAmzTargetDescribeConfigRulesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigRules | str, open_enum_validator(XAmzTargetDescribeConfigRules)
]
