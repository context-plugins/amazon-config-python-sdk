from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_exception_resource_key import RemediationExceptionResourceKey, RemediationExceptionResourceKeyDict


class DescribeRemediationExceptionsRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule."""

    resource_keys: Optional[list[RemediationExceptionResourceKey]] = Field(default=UNSET, alias="ResourceKeys")
    """An exception list of resource exception keys to be processed with the current request. Config adds exception for
    each resource key. For example, Config adds 3 exceptions for 3 resource keys."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of RemediationExceptionResourceKey returned on each page. The default is 25. If you specify 0,
    Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeRemediationExceptionsRequestDict(TypedDict):
    config_rule_name: str
    resource_keys: NotRequired[list[RemediationExceptionResourceKeyDict]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
