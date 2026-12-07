from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_recorder_filter import ConfigurationRecorderFilter, ConfigurationRecorderFilterDict


class ListConfigurationRecordersRequest(SdkBaseModel):
    filters: Optional[list[ConfigurationRecorderFilter]] = Field(default=UNSET, alias="Filters")
    """Filters the results based on a list of ConfigurationRecorderFilter objects that you specify."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to include in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListConfigurationRecordersRequestDict(TypedDict):
    filters: NotRequired[list[ConfigurationRecorderFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
