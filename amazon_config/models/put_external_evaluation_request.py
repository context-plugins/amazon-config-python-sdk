from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .external_evaluation import ExternalEvaluation, ExternalEvaluationDict


class PutExternalEvaluationRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule."""

    external_evaluation: ExternalEvaluation = Field(alias="ExternalEvaluation")


class PutExternalEvaluationRequestDict(TypedDict):
    config_rule_name: str
    external_evaluation: ExternalEvaluationDict
