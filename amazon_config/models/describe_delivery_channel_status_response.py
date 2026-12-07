from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_channel_status import DeliveryChannelStatus, DeliveryChannelStatusDict


class DescribeDeliveryChannelStatusResponse(SdkBaseModel):
    delivery_channels_status: Optional[list[DeliveryChannelStatus]] = Field(
        default=UNSET, alias="DeliveryChannelsStatus"
    )
    """A list that contains the status of a specified delivery channel."""


class DescribeDeliveryChannelStatusResponseDict(TypedDict):
    delivery_channels_status: NotRequired[list[DeliveryChannelStatusDict]]
