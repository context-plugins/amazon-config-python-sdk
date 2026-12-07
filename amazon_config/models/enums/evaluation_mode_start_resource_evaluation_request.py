from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationModeStartResourceEvaluationRequest(str, Enum):
    """The mode of an evaluation. The only valid value for this API is PROACTIVE."""

    DETECTIVE = "DETECTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


EvaluationModeStartResourceEvaluationRequestOrStr: TypeAlias = Annotated[
    EvaluationModeStartResourceEvaluationRequest | str,
    open_enum_validator(EvaluationModeStartResourceEvaluationRequest),
]
