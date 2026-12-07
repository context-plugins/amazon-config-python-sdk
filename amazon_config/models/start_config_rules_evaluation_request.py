from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartConfigRulesEvaluationRequest(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """The list of names of Config rules that you want to run evaluations for."""


class StartConfigRulesEvaluationRequestDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
