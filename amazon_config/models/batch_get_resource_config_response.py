from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .base_configuration_item import BaseConfigurationItem, BaseConfigurationItemDict
from .resource_key import ResourceKey, ResourceKeyDict


class BatchGetResourceConfigResponse(SdkBaseModel):
    base_configuration_items: Optional[list[BaseConfigurationItem]] = Field(
        default=UNSET, alias="baseConfigurationItems"
    )
    """A list that contains the current configuration of one or more resources."""

    unprocessed_resource_keys: Optional[list[ResourceKey]] = Field(default=UNSET, alias="unprocessedResourceKeys")
    """A list of resource keys that were not processed with the current response. The unprocessesResourceKeys value is
    in the same form as ResourceKeys, so the value can be directly provided to a subsequent BatchGetResourceConfig
    operation. If there are no unprocessed resource keys, the response contains an empty unprocessedResourceKeys
    list."""


class BatchGetResourceConfigResponseDict(TypedDict):
    base_configuration_items: NotRequired[list[BaseConfigurationItemDict]]
    unprocessed_resource_keys: NotRequired[list[ResourceKeyDict]]
