from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_info import QueryInfo, QueryInfoDict


class SelectAggregateResourceConfigResponse(SdkBaseModel):
    results: Optional[list[str]] = Field(default=UNSET, alias="Results")
    """Returns the results for the SQL query."""

    query_info: Optional[QueryInfo] = Field(default=UNSET, alias="QueryInfo")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class SelectAggregateResourceConfigResponseDict(TypedDict):
    results: NotRequired[list[str]]
    query_info: NotRequired[QueryInfoDict]
    next_token: NotRequired[str]
