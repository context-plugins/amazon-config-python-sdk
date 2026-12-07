from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomPolicyDetails(SdkBaseModel):
    policy_runtime: str = Field(alias="PolicyRuntime")
    """The runtime system for your Config Custom Policy rule. Guard is a policy-as-code language that allows you to
    write policies that are enforced by Config Custom Policy rules. For more information about Guard, see the Guard
    GitHub Repository."""

    policy_text: str = Field(alias="PolicyText")
    """The policy definition containing the logic for your Config Custom Policy rule."""

    enable_debug_log_delivery: Optional[bool] = Field(default=UNSET, alias="EnableDebugLogDelivery")
    """The boolean expression for enabling debug logging for your Config Custom Policy rule. The default value is
    false."""


class CustomPolicyDetailsDict(TypedDict):
    policy_runtime: str
    policy_text: str
    enable_debug_log_delivery: NotRequired[bool]
