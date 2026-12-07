from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeliverConfigSnapshotRequest(SdkBaseModel):
    delivery_channel_name: str = Field(alias="deliveryChannelName")
    """The name of the delivery channel through which the snapshot is delivered."""


class DeliverConfigSnapshotRequestDict(TypedDict):
    delivery_channel_name: str
