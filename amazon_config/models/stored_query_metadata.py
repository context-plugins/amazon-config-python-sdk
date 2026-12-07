from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StoredQueryMetadata(SdkBaseModel):
    query_id: str = Field(alias="QueryId")
    """The ID of the query."""

    query_arn: str = Field(alias="QueryArn")
    """Amazon Resource Name (ARN) of the query. For example,
    arn:partition:service:region:account-id:resource-type/resource-name/resource-id."""

    query_name: str = Field(alias="QueryName")
    """The name of the query."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A unique description for the query."""


class StoredQueryMetadataDict(TypedDict):
    query_id: str
    query_arn: str
    query_name: str
    description: NotRequired[str]
