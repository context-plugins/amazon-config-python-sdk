from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_mode import EvaluationModeOrStr
from .enums.rule_evaluation_visibility_describe_config_rules_filters import (
    RuleEvaluationVisibilityDescribeConfigRulesFiltersOrStr,
)


class DescribeConfigRulesFilters(SdkBaseModel):
    evaluation_mode: Optional[EvaluationModeOrStr] = Field(default=UNSET, alias="EvaluationMode")
    """The mode of an evaluation. The valid values are Detective or Proactive."""

    rule_evaluation_visibility: Optional[RuleEvaluationVisibilityDescribeConfigRulesFiltersOrStr] = Field(
        default=UNSET, alias="RuleEvaluationVisibility"
    )
    """Filters the results by RuleEvaluationVisibility."""


class DescribeConfigRulesFiltersDict(TypedDict):
    evaluation_mode: NotRequired[EvaluationModeOrStr]
    rule_evaluation_visibility: NotRequired[RuleEvaluationVisibilityDescribeConfigRulesFiltersOrStr]
