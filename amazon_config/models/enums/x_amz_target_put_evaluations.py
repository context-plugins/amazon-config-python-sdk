from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEvaluations(str, Enum):
    STARLING_DOVE_SERVICE_PUT_EVALUATIONS = "StarlingDoveService.PutEvaluations"

    __str__ = str.__str__


XAmzTargetPutEvaluationsOrStr: TypeAlias = Annotated[
    XAmzTargetPutEvaluations | str, open_enum_validator(XAmzTargetPutEvaluations)
]
