from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retention_configuration import RetentionConfiguration, RetentionConfigurationDict


class DescribeRetentionConfigurationsResponse(SdkBaseModel):
    retention_configurations: Optional[list[RetentionConfiguration]] = Field(
        default=UNSET, alias="RetentionConfigurations"
    )
    """Returns a retention configuration object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeRetentionConfigurationsResponseDict(TypedDict):
    retention_configurations: NotRequired[list[RetentionConfigurationDict]]
    next_token: NotRequired[str]
