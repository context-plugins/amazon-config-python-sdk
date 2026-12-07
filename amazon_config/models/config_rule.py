from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.config_rule_state import ConfigRuleStateOrStr
from .enums.maximum_execution_frequency_config_rule import MaximumExecutionFrequencyConfigRuleOrStr
from .enums.rule_evaluation_visibility import RuleEvaluationVisibilityOrStr
from .evaluation_mode_configuration import EvaluationModeConfiguration, EvaluationModeConfigurationDict
from .scope import Scope, ScopeDict
from .source import Source, SourceDict


class ConfigRule(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name that you assign to the Config rule. The name is required if you are adding a new rule."""

    config_rule_arn: Optional[str] = Field(default=UNSET, alias="ConfigRuleArn")
    """The Amazon Resource Name (ARN) of the Config rule."""

    config_rule_id: Optional[str] = Field(default=UNSET, alias="ConfigRuleId")
    """The ID of the Config rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you provide for the Config rule."""

    scope: Optional[Scope] = Field(default=UNSET, alias="Scope")
    source: Source = Field(alias="Source")
    input_parameters: Optional[str] = Field(default=UNSET, alias="InputParameters")
    """A string, in JSON format, that is passed to the Config rule Lambda function."""

    maximum_execution_frequency: Optional[MaximumExecutionFrequencyConfigRuleOrStr] = Field(
        default=UNSET, alias="MaximumExecutionFrequency"
    )
    """The maximum frequency with which Config runs evaluations for a rule. You can specify a value for
    MaximumExecutionFrequency when: This is for an Config managed rule that is triggered at a periodic frequency. Your
    custom rule is triggered when Config delivers the configuration snapshot. For more information, see
    ConfigSnapshotDeliveryProperties. By default, rules with a periodic trigger are evaluated every 24 hours. To change
    the frequency, specify a valid value for the MaximumExecutionFrequency parameter."""

    config_rule_state: Optional[ConfigRuleStateOrStr] = Field(default=UNSET, alias="ConfigRuleState")
    """Indicates whether the Config rule is active or is currently being deleted by Config. It can also indicate the
    evaluation status for the Config rule. Config sets the state of the rule to EVALUATING temporarily after you use the
    StartConfigRulesEvaluation request to evaluate your resources against the Config rule. Config sets the state of the
    rule to DELETING_RESULTS temporarily after you use the DeleteEvaluationResults request to delete the current
    evaluation results for the Config rule. Config temporarily sets the state of a rule to DELETING after you use the
    DeleteConfigRule request to delete"""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """Service principal name of the service that created the rule. The field is populated only if the service-linked
    rule is created by a service. The field is empty if you create your own rule."""

    evaluation_modes: Optional[list[EvaluationModeConfiguration]] = Field(default=UNSET, alias="EvaluationModes")
    """The modes the Config rule can be evaluated in. The valid values are distinct objects. By default, the value is
    Detective evaluation mode only."""

    rule_evaluation_visibility: Optional[RuleEvaluationVisibilityOrStr] = Field(
        default=UNSET, alias="RuleEvaluationVisibility"
    )
    """Indicates whether you can get Evaluations for the Config rule. You can get Evaluations for the Amazon Web
    Services Config rule if this value is EXTERNAL. You cannot get Evaluations for the Amazon Web Services Config rule
    if this value is INTERNAL."""


class ConfigRuleDict(TypedDict):
    config_rule_name: NotRequired[str]
    config_rule_arn: NotRequired[str]
    config_rule_id: NotRequired[str]
    description: NotRequired[str]
    scope: NotRequired[ScopeDict]
    source: SourceDict
    input_parameters: NotRequired[str]
    maximum_execution_frequency: NotRequired[MaximumExecutionFrequencyConfigRuleOrStr]
    config_rule_state: NotRequired[ConfigRuleStateOrStr]
    created_by: NotRequired[str]
    evaluation_modes: NotRequired[list[EvaluationModeConfigurationDict]]
    rule_evaluation_visibility: NotRequired[RuleEvaluationVisibilityOrStr]
