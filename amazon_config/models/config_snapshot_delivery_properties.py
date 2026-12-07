from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_frequency import DeliveryFrequencyOrStr


class ConfigSnapshotDeliveryProperties(SdkBaseModel):
    delivery_frequency: Optional[DeliveryFrequencyOrStr] = Field(default=UNSET, alias="deliveryFrequency")
    """The frequency with which Config delivers configuration snapshots."""


class ConfigSnapshotDeliveryPropertiesDict(TypedDict):
    delivery_frequency: NotRequired[DeliveryFrequencyOrStr]
