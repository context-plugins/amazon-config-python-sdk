from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aggregate_resource_identifier import AggregateResourceIdentifier, AggregateResourceIdentifierDict


class GetAggregateResourceConfigRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    resource_identifier: AggregateResourceIdentifier = Field(alias="ResourceIdentifier")


class GetAggregateResourceConfigRequestDict(TypedDict):
    configuration_aggregator_name: str
    resource_identifier: AggregateResourceIdentifierDict
