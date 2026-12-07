from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartResourceEvaluation(str, Enum):
    STARLING_DOVE_SERVICE_START_RESOURCE_EVALUATION = "StarlingDoveService.StartResourceEvaluation"

    __str__ = str.__str__


XAmzTargetStartResourceEvaluationOrStr: TypeAlias = Annotated[
    XAmzTargetStartResourceEvaluation | str, open_enum_validator(XAmzTargetStartResourceEvaluation)
]
