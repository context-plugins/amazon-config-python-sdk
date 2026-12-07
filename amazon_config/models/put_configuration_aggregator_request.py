from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_aggregation_source import AccountAggregationSource, AccountAggregationSourceDict
from .aggregator_filters import AggregatorFilters, AggregatorFiltersDict
from .organization_aggregation_source import OrganizationAggregationSource, OrganizationAggregationSourceDict
from .tag_model import TagModel, TagModelDict


class PutConfigurationAggregatorRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    account_aggregation_sources: Optional[list[AccountAggregationSource]] = Field(
        default=UNSET, alias="AccountAggregationSources"
    )
    """A list of AccountAggregationSource object."""

    organization_aggregation_source: Optional[OrganizationAggregationSource] = Field(
        default=UNSET, alias="OrganizationAggregationSource"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """An array of tag object."""

    aggregator_filters: Optional[AggregatorFilters] = Field(default=UNSET, alias="AggregatorFilters")


class PutConfigurationAggregatorRequestDict(TypedDict):
    configuration_aggregator_name: str
    account_aggregation_sources: NotRequired[list[AccountAggregationSourceDict]]
    organization_aggregation_source: NotRequired[OrganizationAggregationSourceDict]
    tags: NotRequired[list[TagModelDict]]
    aggregator_filters: NotRequired[AggregatorFiltersDict]
