from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutExternalEvaluation(str, Enum):
    STARLING_DOVE_SERVICE_PUT_EXTERNAL_EVALUATION = "StarlingDoveService.PutExternalEvaluation"

    __str__ = str.__str__


XAmzTargetPutExternalEvaluationOrStr: TypeAlias = Annotated[
    XAmzTargetPutExternalEvaluation | str, open_enum_validator(XAmzTargetPutExternalEvaluation)
]
