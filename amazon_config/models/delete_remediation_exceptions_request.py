from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .remediation_exception_resource_key import RemediationExceptionResourceKey, RemediationExceptionResourceKeyDict


class DeleteRemediationExceptionsRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule for which you want to delete remediation exception configuration."""

    resource_keys: list[RemediationExceptionResourceKey] = Field(alias="ResourceKeys")
    """An exception list of resource exception keys to be processed with the current request. Config adds exception for
    each resource key. For example, Config adds 3 exceptions for 3 resource keys."""


class DeleteRemediationExceptionsRequestDict(TypedDict):
    config_rule_name: str
    resource_keys: list[RemediationExceptionResourceKeyDict]
