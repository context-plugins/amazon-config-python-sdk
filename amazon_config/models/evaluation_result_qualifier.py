from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_mode import EvaluationModeOrStr


class EvaluationResultQualifier(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of the Config rule that was used in the evaluation."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of Amazon Web Services resource that was evaluated."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the evaluated Amazon Web Services resource."""

    evaluation_mode: Optional[EvaluationModeOrStr] = Field(default=UNSET, alias="EvaluationMode")
    """The mode of an evaluation. The valid values are Detective or Proactive."""


class EvaluationResultQualifierDict(TypedDict):
    config_rule_name: NotRequired[str]
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    evaluation_mode: NotRequired[EvaluationModeOrStr]
