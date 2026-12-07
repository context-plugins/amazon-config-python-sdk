from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleEvaluationVisibility(str, Enum):
    """Indicates whether you can get Evaluations for the Config rule. You can get Evaluations for the Amazon Web
    Services Config rule if this value is EXTERNAL. You cannot get Evaluations for the Amazon Web Services Config rule
    if this value is INTERNAL."""

    EXTERNAL = "EXTERNAL"
    INTERNAL = "INTERNAL"

    __str__ = str.__str__


RuleEvaluationVisibilityOrStr: TypeAlias = Annotated[
    RuleEvaluationVisibility | str, open_enum_validator(RuleEvaluationVisibility)
]
