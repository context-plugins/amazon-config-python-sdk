from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_aggregator import ConfigurationAggregator, ConfigurationAggregatorDict


class PutConfigurationAggregatorResponse(SdkBaseModel):
    configuration_aggregator: Optional[ConfigurationAggregator] = Field(default=UNSET, alias="ConfigurationAggregator")


class PutConfigurationAggregatorResponseDict(TypedDict):
    configuration_aggregator: NotRequired[ConfigurationAggregatorDict]
