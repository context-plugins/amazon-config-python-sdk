from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationMode(str, Enum):
    """The mode of an evaluation. The valid values are Detective or Proactive."""

    DETECTIVE = "DETECTIVE"
    PROACTIVE = "PROACTIVE"

    __str__ = str.__str__


EvaluationModeOrStr: TypeAlias = Annotated[EvaluationMode | str, open_enum_validator(EvaluationMode)]
