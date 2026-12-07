from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. The following resources
    are supported: ConfigurationRecorder ConfigRule OrganizationConfigRule ConformancePack OrganizationConformancePack
    ConfigurationAggregator AggregationAuthorization StoredQuery Connector"""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of tags returned on each page. The limit maximum is 50. You cannot specify a number greater
    than 50. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
    limit: NotRequired[int]
    next_token: NotRequired[str]
