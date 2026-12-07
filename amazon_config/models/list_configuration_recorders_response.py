from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_recorder_summary import ConfigurationRecorderSummary, ConfigurationRecorderSummaryDict


class ListConfigurationRecordersResponse(SdkBaseModel):
    configuration_recorder_summaries: list[ConfigurationRecorderSummary] = Field(alias="ConfigurationRecorderSummaries")
    """A list of ConfigurationRecorderSummary objects that includes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListConfigurationRecordersResponseDict(TypedDict):
    configuration_recorder_summaries: list[ConfigurationRecorderSummaryDict]
    next_token: NotRequired[str]
