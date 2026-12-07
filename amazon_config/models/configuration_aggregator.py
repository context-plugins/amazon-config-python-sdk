from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .account_aggregation_source import AccountAggregationSource, AccountAggregationSourceDict
from .aggregator_filters import AggregatorFilters, AggregatorFiltersDict
from .organization_aggregation_source import OrganizationAggregationSource, OrganizationAggregationSourceDict


class ConfigurationAggregator(SdkBaseModel):
    configuration_aggregator_name: Optional[str] = Field(default=UNSET, alias="ConfigurationAggregatorName")
    """The name of the aggregator."""

    configuration_aggregator_arn: Optional[str] = Field(default=UNSET, alias="ConfigurationAggregatorArn")
    """The Amazon Resource Name (ARN) of the aggregator."""

    account_aggregation_sources: Optional[list[AccountAggregationSource]] = Field(
        default=UNSET, alias="AccountAggregationSources"
    )
    """Provides a list of source accounts and regions to be aggregated."""

    organization_aggregation_source: Optional[OrganizationAggregationSource] = Field(
        default=UNSET, alias="OrganizationAggregationSource"
    )
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time stamp when the configuration aggregator was created."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time of the last update."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """Amazon Web Services service that created the configuration aggregator."""

    aggregator_filters: Optional[AggregatorFilters] = Field(default=UNSET, alias="AggregatorFilters")


class ConfigurationAggregatorDict(TypedDict):
    configuration_aggregator_name: NotRequired[str]
    configuration_aggregator_arn: NotRequired[str]
    account_aggregation_sources: NotRequired[list[AccountAggregationSourceDict]]
    organization_aggregation_source: NotRequired[OrganizationAggregationSourceDict]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    aggregator_filters: NotRequired[AggregatorFiltersDict]
