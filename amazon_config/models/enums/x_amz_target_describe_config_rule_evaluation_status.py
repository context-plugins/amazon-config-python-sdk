from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConfigRuleEvaluationStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULE_EVALUATION_STATUS = "StarlingDoveService.DescribeConfigRuleEvaluationStatus"

    __str__ = str.__str__


XAmzTargetDescribeConfigRuleEvaluationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConfigRuleEvaluationStatus | str,
    open_enum_validator(XAmzTargetDescribeConfigRuleEvaluationStatus),
]
