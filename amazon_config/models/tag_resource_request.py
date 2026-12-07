from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. The following resources
    are supported: ConfigurationRecorder ConfigRule OrganizationConfigRule ConformancePack OrganizationConformancePack
    ConfigurationAggregator AggregationAuthorization StoredQuery Connector"""

    tags: list[TagModel] = Field(alias="Tags")
    """An array of tag object."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
