from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartConfigRulesEvaluation(str, Enum):
    STARLING_DOVE_SERVICE_START_CONFIG_RULES_EVALUATION = "StarlingDoveService.StartConfigRulesEvaluation"

    __str__ = str.__str__


XAmzTargetStartConfigRulesEvaluationOrStr: TypeAlias = Annotated[
    XAmzTargetStartConfigRulesEvaluation | str, open_enum_validator(XAmzTargetStartConfigRulesEvaluation)
]
