from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRemediationConfigurationRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule for which you want to delete remediation configuration."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of a resource."""


class DeleteRemediationConfigurationRequestDict(TypedDict):
    config_rule_name: str
    resource_type: NotRequired[str]
