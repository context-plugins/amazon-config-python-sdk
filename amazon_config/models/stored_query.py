from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StoredQuery(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The ID of the query."""

    query_arn: Optional[str] = Field(default=UNSET, alias="QueryArn")
    """Amazon Resource Name (ARN) of the query. For example,
    arn:partition:service:region:account-id:resource-type/resource-name/resource-id."""

    query_name: str = Field(alias="QueryName")
    """The name of the query."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A unique description for the query."""

    expression: Optional[str] = Field(default=UNSET, alias="Expression")
    """The expression of the query. For example, SELECT resourceId, resourceType,
    supplementaryConfiguration.BucketVersioningConfiguration.status WHERE resourceType = 'AWS::S3::Bucket' AND
    supplementaryConfiguration.BucketVersioningConfiguration.status = 'Off'."""


class StoredQueryDict(TypedDict):
    query_id: NotRequired[str]
    query_arn: NotRequired[str]
    query_name: str
    description: NotRequired[str]
    expression: NotRequired[str]
