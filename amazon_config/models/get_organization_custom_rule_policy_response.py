from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOrganizationCustomRulePolicyResponse(SdkBaseModel):
    policy_text: Optional[str] = Field(default=UNSET, alias="PolicyText")
    """The policy definition containing the logic for your organization Config Custom Policy rule."""


class GetOrganizationCustomRulePolicyResponseDict(TypedDict):
    policy_text: NotRequired[str]
