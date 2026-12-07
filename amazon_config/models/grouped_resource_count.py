from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GroupedResourceCount(SdkBaseModel):
    group_name: str = Field(alias="GroupName")
    """The name of the group that can be region, account ID, or resource type. For example, region1, region2 if the
    region was chosen as GroupByKey."""

    resource_count: int = Field(alias="ResourceCount")
    """The number of resources in the group."""


class GroupedResourceCountDict(TypedDict):
    group_name: str
    resource_count: int
