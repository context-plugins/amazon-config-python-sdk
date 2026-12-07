from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_key import ResourceKey, ResourceKeyDict


class StartRemediationExecutionRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The list of names of Config rules that you want to run remediation execution for."""

    resource_keys: list[ResourceKey] = Field(alias="ResourceKeys")
    """A list of resource keys to be processed with the current request. Each element in the list consists of the
    resource type and resource ID."""


class StartRemediationExecutionRequestDict(TypedDict):
    config_rule_name: str
    resource_keys: list[ResourceKeyDict]
