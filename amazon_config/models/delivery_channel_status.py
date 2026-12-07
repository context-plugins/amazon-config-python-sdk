from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_export_delivery_info import ConfigExportDeliveryInfo, ConfigExportDeliveryInfoDict
from .config_stream_delivery_info import ConfigStreamDeliveryInfo, ConfigStreamDeliveryInfoDict


class DeliveryChannelStatus(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the delivery channel."""

    config_snapshot_delivery_info: Optional[ConfigExportDeliveryInfo] = Field(
        default=UNSET, alias="configSnapshotDeliveryInfo"
    )
    config_history_delivery_info: Optional[ConfigExportDeliveryInfo] = Field(
        default=UNSET, alias="configHistoryDeliveryInfo"
    )
    config_stream_delivery_info: Optional[ConfigStreamDeliveryInfo] = Field(
        default=UNSET, alias="configStreamDeliveryInfo"
    )


class DeliveryChannelStatusDict(TypedDict):
    name: NotRequired[str]
    config_snapshot_delivery_info: NotRequired[ConfigExportDeliveryInfoDict]
    config_history_delivery_info: NotRequired[ConfigExportDeliveryInfoDict]
    config_stream_delivery_info: NotRequired[ConfigStreamDeliveryInfoDict]
