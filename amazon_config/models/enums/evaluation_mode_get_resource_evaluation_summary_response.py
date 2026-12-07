from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationModeGetResourceEvaluationSummaryResponse(str, Enum):
    """Lists results of the mode that you requested to retrieve the resource evaluation summary. The valid values are
    Detective or Proactive."""

    DETECTIVE = "DETECTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


EvaluationModeGetResourceEvaluationSummaryResponseOrStr: TypeAlias = Annotated[
    EvaluationModeGetResourceEvaluationSummaryResponse | str,
    open_enum_validator(EvaluationModeGetResourceEvaluationSummaryResponse),
]
