from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleEvaluationVisibilityDescribeConfigRulesFilters(str, Enum):
    """Filters the results by RuleEvaluationVisibility."""

    EXTERNAL = "EXTERNAL"
    INTERNAL = "INTERNAL"

    __str__ = str.__str__


RuleEvaluationVisibilityDescribeConfigRulesFiltersOrStr: TypeAlias = Annotated[
    RuleEvaluationVisibilityDescribeConfigRulesFilters | str,
    open_enum_validator(RuleEvaluationVisibilityDescribeConfigRulesFilters),
]
