from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeRetentionConfigurationsRequest(SdkBaseModel):
    retention_configuration_names: Optional[list[str]] = Field(default=UNSET, alias="RetentionConfigurationNames")
    """A list of names of retention configurations for which you want details. If you do not specify a name, Config
    returns details for all the retention configurations for that account. Currently, Config supports only one retention
    configuration per region in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeRetentionConfigurationsRequestDict(TypedDict):
    retention_configuration_names: NotRequired[list[str]]
    next_token: NotRequired[str]
