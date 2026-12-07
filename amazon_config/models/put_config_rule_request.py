from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_rule import ConfigRule, ConfigRuleDict
from .tag_model import TagModel, TagModelDict


class PutConfigRuleRequest(SdkBaseModel):
    config_rule: ConfigRule = Field(alias="ConfigRule")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """An array of tag object."""


class PutConfigRuleRequestDict(TypedDict):
    config_rule: ConfigRuleDict
    tags: NotRequired[list[TagModelDict]]
