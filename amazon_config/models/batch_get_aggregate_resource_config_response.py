from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_resource_identifier import AggregateResourceIdentifier, AggregateResourceIdentifierDict
from .base_configuration_item import BaseConfigurationItem, BaseConfigurationItemDict


class BatchGetAggregateResourceConfigResponse(SdkBaseModel):
    base_configuration_items: Optional[list[BaseConfigurationItem]] = Field(
        default=UNSET, alias="BaseConfigurationItems"
    )
    """A list that contains the current configuration of one or more resources."""

    unprocessed_resource_identifiers: Optional[list[AggregateResourceIdentifier]] = Field(
        default=UNSET, alias="UnprocessedResourceIdentifiers"
    )
    """A list of resource identifiers that were not processed with current scope. The list is empty if all the resources
    are processed."""


class BatchGetAggregateResourceConfigResponseDict(TypedDict):
    base_configuration_items: NotRequired[list[BaseConfigurationItemDict]]
    unprocessed_resource_identifiers: NotRequired[list[AggregateResourceIdentifierDict]]
