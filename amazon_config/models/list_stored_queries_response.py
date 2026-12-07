from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stored_query_metadata import StoredQueryMetadata, StoredQueryMetadataDict


class ListStoredQueriesResponse(SdkBaseModel):
    stored_query_metadata: Optional[list[StoredQueryMetadata]] = Field(default=UNSET, alias="StoredQueryMetadata")
    """A list of StoredQueryMetadata objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous paginated request didn't return all of the remaining results, the response object's NextToken
    parameter value is set to a token. To retrieve the next set of results, call this operation again and assign that
    token to the request object's NextToken parameter. If there are no remaining results, the previous response object's
    NextToken parameter is set to null."""


class ListStoredQueriesResponseDict(TypedDict):
    stored_query_metadata: NotRequired[list[StoredQueryMetadataDict]]
    next_token: NotRequired[str]
