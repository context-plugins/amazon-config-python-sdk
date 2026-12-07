from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCustomRulePolicyResponse(SdkBaseModel):
    policy_text: Optional[str] = Field(default=UNSET, alias="PolicyText")
    """The policy definition containing the logic for your Config Custom Policy rule."""


class GetCustomRulePolicyResponseDict(TypedDict):
    policy_text: NotRequired[str]
