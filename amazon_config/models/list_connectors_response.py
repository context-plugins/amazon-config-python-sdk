from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_summary import ConnectorSummary, ConnectorSummaryDict


class ListConnectorsResponse(SdkBaseModel):
    connector_summaries: list[ConnectorSummary] = Field(alias="ConnectorSummaries")
    """A list of ConnectorSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListConnectorsResponseDict(TypedDict):
    connector_summaries: list[ConnectorSummaryDict]
    next_token: NotRequired[str]
