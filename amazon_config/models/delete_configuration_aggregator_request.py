from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConfigurationAggregatorRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""


class DeleteConfigurationAggregatorRequestDict(TypedDict):
    configuration_aggregator_name: str
