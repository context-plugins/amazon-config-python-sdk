from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aggregate_resource_identifier import AggregateResourceIdentifier, AggregateResourceIdentifierDict


class BatchGetAggregateResourceConfigRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    resource_identifiers: list[AggregateResourceIdentifier] = Field(alias="ResourceIdentifiers")
    """A list of aggregate ResourceIdentifiers objects."""


class BatchGetAggregateResourceConfigRequestDict(TypedDict):
    configuration_aggregator_name: str
    resource_identifiers: list[AggregateResourceIdentifierDict]
