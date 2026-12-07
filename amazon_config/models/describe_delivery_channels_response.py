from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_channel import DeliveryChannel, DeliveryChannelDict


class DescribeDeliveryChannelsResponse(SdkBaseModel):
    delivery_channels: Optional[list[DeliveryChannel]] = Field(default=UNSET, alias="DeliveryChannels")
    """A list that contains the descriptions of the specified delivery channel."""


class DescribeDeliveryChannelsResponseDict(TypedDict):
    delivery_channels: NotRequired[list[DeliveryChannelDict]]
