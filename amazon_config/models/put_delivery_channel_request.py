from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .delivery_channel import DeliveryChannel, DeliveryChannelDict


class PutDeliveryChannelRequest(SdkBaseModel):
    delivery_channel: DeliveryChannel = Field(alias="DeliveryChannel")


class PutDeliveryChannelRequestDict(TypedDict):
    delivery_channel: DeliveryChannelDict
