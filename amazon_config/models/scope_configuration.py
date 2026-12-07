from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScopeConfiguration(SdkBaseModel):
    scope_type: str = Field(alias="scopeType")
    """The type of scope for the third-party cloud resources. Valid values include: tenant – Applies to all resources in
    an Azure tenant subscription – Applies to resources in the Azure subscriptions you specify organization – Applies to
    all resources in a Google Cloud organization project – Applies to resources in the Google Cloud projects you
    specify"""

    scope_values: Optional[list[str]] = Field(default=UNSET, alias="scopeValues")
    """The list of specific scope values for the third-party cloud resources. For example, a list of Azure subscription
    IDs, or a list of Google Cloud project IDs. Don't specify scopeValues when scopeType is tenant or organization."""

    all_regions: bool = Field(alias="allRegions")
    """Specifies whether to record resources from all supported regions for the third-party cloud service provider."""

    included_regions: Optional[list[str]] = Field(default=UNSET, alias="includedRegions")
    """The list of regions from the third-party cloud service provider to include when recording resources. Used when
    allRegions is set to false."""


class ScopeConfigurationDict(TypedDict):
    scope_type: str
    scope_values: NotRequired[list[str]]
    all_regions: bool
    included_regions: NotRequired[list[str]]
