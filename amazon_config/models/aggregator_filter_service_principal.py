from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aggregator_filter_service_principal import TypeAggregatorFilterServicePrincipalOrStr


class AggregatorFilterServicePrincipal(SdkBaseModel):
    type_: Optional[TypeAggregatorFilterServicePrincipalOrStr] = Field(default=UNSET, alias="Type")
    """The type of service principal filter to apply. INCLUDE specifies that the list of service principals in the Value
    field will be aggregated and no other service principals will be filtered."""

    value: Optional[list[str]] = Field(default=UNSET, alias="Value")
    """Comma-separated list of service principals for the linked Amazon Web Services services to filter your aggregated
    service-linked configuration recorders."""


class AggregatorFilterServicePrincipalDict(TypedDict):
    type_: NotRequired[TypeAggregatorFilterServicePrincipalOrStr]
    value: NotRequired[list[str]]
