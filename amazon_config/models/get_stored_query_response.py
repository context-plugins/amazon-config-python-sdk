from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stored_query import StoredQuery, StoredQueryDict


class GetStoredQueryResponse(SdkBaseModel):
    stored_query: Optional[StoredQuery] = Field(default=UNSET, alias="StoredQuery")


class GetStoredQueryResponseDict(TypedDict):
    stored_query: NotRequired[StoredQueryDict]
