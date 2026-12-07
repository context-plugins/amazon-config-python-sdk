from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDeliveryChannelStatusRequest(SdkBaseModel):
    delivery_channel_names: Optional[list[str]] = Field(default=UNSET, alias="DeliveryChannelNames")
    """A list of delivery channel names."""


class DescribeDeliveryChannelStatusRequestDict(TypedDict):
    delivery_channel_names: NotRequired[list[str]]
