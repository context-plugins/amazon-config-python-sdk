from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConfigRuleRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule that you want to delete."""


class DeleteConfigRuleRequestDict(TypedDict):
    config_rule_name: str
