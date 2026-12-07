from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .remediation_exception_resource_key import RemediationExceptionResourceKey, RemediationExceptionResourceKeyDict


class PutRemediationExceptionsRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule for which you want to create remediation exception."""

    resource_keys: list[RemediationExceptionResourceKey] = Field(alias="ResourceKeys")
    """An exception list of resource exception keys to be processed with the current request. Config adds exception for
    each resource key. For example, Config adds 3 exceptions for 3 resource keys."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message contains an explanation of the exception."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The exception is automatically deleted after the expiration date."""


class PutRemediationExceptionsRequestDict(TypedDict):
    config_rule_name: str
    resource_keys: list[RemediationExceptionResourceKeyDict]
    message: NotRequired[str]
    expiration_time: NotRequired[RFC3339DateTime]
