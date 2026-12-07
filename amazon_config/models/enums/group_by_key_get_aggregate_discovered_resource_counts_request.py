from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupByKeyGetAggregateDiscoveredResourceCountsRequest(str, Enum):
    """The key to group the resource counts."""

    RESOURCE_TYPE = "RESOURCE_TYPE"
    ACCOUNT_ID = "ACCOUNT_ID"
    AWS_REGION = "AWS_REGION"

    __str__ = str.__str__


GroupByKeyGetAggregateDiscoveredResourceCountsRequestOrStr: TypeAlias = Annotated[
    GroupByKeyGetAggregateDiscoveredResourceCountsRequest | str,
    open_enum_validator(GroupByKeyGetAggregateDiscoveredResourceCountsRequest),
]
