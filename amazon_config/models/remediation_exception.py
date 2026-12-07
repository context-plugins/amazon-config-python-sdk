from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RemediationException(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule."""

    resource_type: str = Field(alias="ResourceType")
    """The type of a resource."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource (for example., sg-xxxxxx)."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """An explanation of an remediation exception."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The time when the remediation exception will be deleted."""


class RemediationExceptionDict(TypedDict):
    config_rule_name: str
    resource_type: str
    resource_id: str
    message: NotRequired[str]
    expiration_time: NotRequired[RFC3339DateTime]
