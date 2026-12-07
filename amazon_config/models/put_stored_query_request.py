from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stored_query import StoredQuery, StoredQueryDict
from .tag_model import TagModel, TagModelDict


class PutStoredQueryRequest(SdkBaseModel):
    stored_query: StoredQuery = Field(alias="StoredQuery")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of Tags object."""


class PutStoredQueryRequestDict(TypedDict):
    stored_query: StoredQueryDict
    tags: NotRequired[list[TagModelDict]]
