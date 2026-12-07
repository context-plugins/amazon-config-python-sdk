from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregator_filter_resource_type import AggregatorFilterResourceType, AggregatorFilterResourceTypeDict
from .aggregator_filter_service_principal import AggregatorFilterServicePrincipal, AggregatorFilterServicePrincipalDict


class AggregatorFilters(SdkBaseModel):
    resource_type: Optional[AggregatorFilterResourceType] = Field(default=UNSET, alias="ResourceType")
    service_principal: Optional[AggregatorFilterServicePrincipal] = Field(default=UNSET, alias="ServicePrincipal")


class AggregatorFiltersDict(TypedDict):
    resource_type: NotRequired[AggregatorFilterResourceTypeDict]
    service_principal: NotRequired[AggregatorFilterServicePrincipalDict]
