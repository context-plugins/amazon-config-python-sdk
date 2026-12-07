from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.chronological_order import ChronologicalOrderOrStr
from .enums.resource_type_variant_tweggi import ResourceTypeVariantTweggiOrStr


class GetResourceConfigHistoryRequest(SdkBaseModel):
    resource_type: ResourceTypeVariantTweggiOrStr = Field(alias="resourceType")
    """The resource type."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource (for example., sg-xxxxxx)."""

    later_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="laterTime")
    """The chronologically latest time in the time range for which the history requested. If not specified, current time
    is taken."""

    earlier_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="earlierTime")
    """The chronologically earliest time in the time range for which the history requested. If not specified, the action
    returns paginated results that contain configuration items that start when the first configuration item was
    recorded."""

    chronological_order: Optional[ChronologicalOrderOrStr] = Field(default=UNSET, alias="chronologicalOrder")
    """The chronological order for configuration items listed. By default, the results are listed in reverse
    chronological order."""

    limit: Optional[int] = UNSET
    """The maximum number of configuration items returned on each page. The default is 10. You cannot specify a number
    greater than 100. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetResourceConfigHistoryRequestDict(TypedDict):
    resource_type: ResourceTypeVariantTweggiOrStr
    resource_id: str
    later_time: NotRequired[RFC3339DateTime]
    earlier_time: NotRequired[RFC3339DateTime]
    chronological_order: NotRequired[ChronologicalOrderOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
