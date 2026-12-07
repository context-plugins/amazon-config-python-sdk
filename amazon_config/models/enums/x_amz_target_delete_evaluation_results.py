from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEvaluationResults(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_EVALUATION_RESULTS = "StarlingDoveService.DeleteEvaluationResults"

    __str__ = str.__str__


XAmzTargetDeleteEvaluationResultsOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEvaluationResults | str, open_enum_validator(XAmzTargetDeleteEvaluationResults)
]
