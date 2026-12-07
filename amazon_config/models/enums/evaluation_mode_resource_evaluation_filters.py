from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationModeResourceEvaluationFilters(str, Enum):
    """Filters all resource evaluations results based on an evaluation mode. Currently, DECTECTIVE is not supported as a
    valid value. Ignore other documentation stating otherwise."""

    DETECTIVE = "DETECTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


EvaluationModeResourceEvaluationFiltersOrStr: TypeAlias = Annotated[
    EvaluationModeResourceEvaluationFilters | str, open_enum_validator(EvaluationModeResourceEvaluationFilters)
]
