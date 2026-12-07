from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutStoredQueryResponse(SdkBaseModel):
    query_arn: Optional[str] = Field(default=UNSET, alias="QueryArn")
    """Amazon Resource Name (ARN) of the query. For example,
    arn:partition:service:region:account-id:resource-type/resource-name/resource-id."""


class PutStoredQueryResponseDict(TypedDict):
    query_arn: NotRequired[str]
