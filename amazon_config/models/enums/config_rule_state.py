from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigRuleState(str, Enum):
    """Indicates whether the Config rule is active or is currently being deleted by Config. It can also indicate the
    evaluation status for the Config rule. Config sets the state of the rule to EVALUATING temporarily after you use the
    StartConfigRulesEvaluation request to evaluate your resources against the Config rule. Config sets the state of the
    rule to DELETING_RESULTS temporarily after you use the DeleteEvaluationResults request to delete the current
    evaluation results for the Config rule. Config temporarily sets the state of a rule to DELETING after you use the
    DeleteConfigRule request to delete"""

    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETING_RESULTS = "DELETING_RESULTS"
    EVALUATING = "EVALUATING"

    __str__ = str.__str__


ConfigRuleStateOrStr: TypeAlias = Annotated[ConfigRuleState | str, open_enum_validator(ConfigRuleState)]
