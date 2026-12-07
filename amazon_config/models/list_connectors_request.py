from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_filter import ConnectorFilter, ConnectorFilterDict


class ListConnectorsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to include in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""

    filters: Optional[list[ConnectorFilter]] = Field(default=UNSET, alias="Filters")
    """Filters the results based on a list of ConnectorFilter objects that you specify."""


class ListConnectorsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[ConnectorFilterDict]]
