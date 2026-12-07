from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_key import ResourceKey, ResourceKeyDict


class BatchGetResourceConfigRequest(SdkBaseModel):
    resource_keys: list[ResourceKey] = Field(alias="resourceKeys")
    """A list of resource keys to be processed with the current request. Each element in the list consists of the
    resource type and resource ID."""


class BatchGetResourceConfigRequestDict(TypedDict):
    resource_keys: list[ResourceKeyDict]
