from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeliveryChannelRequest(SdkBaseModel):
    delivery_channel_name: str = Field(alias="DeliveryChannelName")
    """The name of the delivery channel that you want to delete."""


class DeleteDeliveryChannelRequestDict(TypedDict):
    delivery_channel_name: str
