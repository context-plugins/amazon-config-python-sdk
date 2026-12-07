from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_key import ResourceKey, ResourceKeyDict


class DescribeRemediationExecutionStatusRequest(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule."""

    resource_keys: Optional[list[ResourceKey]] = Field(default=UNSET, alias="ResourceKeys")
    """A list of resource keys to be processed with the current request. Each element in the list consists of the
    resource type and resource ID."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of RemediationExecutionStatuses returned on each page. The default is maximum. If you specify
    0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeRemediationExecutionStatusRequestDict(TypedDict):
    config_rule_name: str
    resource_keys: NotRequired[list[ResourceKeyDict]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
