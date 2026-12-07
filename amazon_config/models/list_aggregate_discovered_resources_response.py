from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_resource_identifier import AggregateResourceIdentifier, AggregateResourceIdentifierDict


class ListAggregateDiscoveredResourcesResponse(SdkBaseModel):
    resource_identifiers: Optional[list[AggregateResourceIdentifier]] = Field(
        default=UNSET, alias="ResourceIdentifiers"
    )
    """Returns a list of ResourceIdentifiers objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListAggregateDiscoveredResourcesResponseDict(TypedDict):
    resource_identifiers: NotRequired[list[AggregateResourceIdentifierDict]]
    next_token: NotRequired[str]
