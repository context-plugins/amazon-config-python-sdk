from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_item import ConfigurationItem, ConfigurationItemDict


class GetAggregateResourceConfigResponse(SdkBaseModel):
    configuration_item: Optional[ConfigurationItem] = Field(default=UNSET, alias="ConfigurationItem")


class GetAggregateResourceConfigResponseDict(TypedDict):
    configuration_item: NotRequired[ConfigurationItemDict]
