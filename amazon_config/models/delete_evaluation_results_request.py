from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEvaluationResultsRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule for which you want to delete the evaluation results."""


class DeleteEvaluationResultsRequestDict(TypedDict):
    config_rule_name: str
