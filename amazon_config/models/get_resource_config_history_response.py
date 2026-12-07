from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_item import ConfigurationItem, ConfigurationItemDict


class GetResourceConfigHistoryResponse(SdkBaseModel):
    configuration_items: Optional[list[ConfigurationItem]] = Field(default=UNSET, alias="configurationItems")
    """An array of ConfigurationItems Objects. Contatins the configuration history for one or more resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class GetResourceConfigHistoryResponseDict(TypedDict):
    configuration_items: NotRequired[list[ConfigurationItemDict]]
    next_token: NotRequired[str]
