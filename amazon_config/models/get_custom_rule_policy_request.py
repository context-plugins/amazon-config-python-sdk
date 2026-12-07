from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCustomRulePolicyRequest(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of your Config Custom Policy rule."""


class GetCustomRulePolicyRequestDict(TypedDict):
    config_rule_name: NotRequired[str]
