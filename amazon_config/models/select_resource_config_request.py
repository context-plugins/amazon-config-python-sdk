from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SelectResourceConfigRequest(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """The SQL query SELECT command."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of query results returned on each page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class SelectResourceConfigRequestDict(TypedDict):
    expression: str
    limit: NotRequired[int]
    next_token: NotRequired[str]
