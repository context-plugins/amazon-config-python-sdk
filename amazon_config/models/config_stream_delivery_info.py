from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_status_config_stream_delivery_info import LastStatusConfigStreamDeliveryInfoOrStr


class ConfigStreamDeliveryInfo(SdkBaseModel):
    last_status: Optional[LastStatusConfigStreamDeliveryInfoOrStr] = Field(default=UNSET, alias="lastStatus")
    """Status of the last attempted delivery. Note Providing an SNS topic on a DeliveryChannel for Config is optional.
    If the SNS delivery is turned off, the last status will be Not_Applicable."""

    last_error_code: Optional[str] = Field(default=UNSET, alias="lastErrorCode")
    """The error code from the last attempted delivery."""

    last_error_message: Optional[str] = Field(default=UNSET, alias="lastErrorMessage")
    """The error message from the last attempted delivery."""

    last_status_change_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChangeTime")
    """The time from the last status change."""


class ConfigStreamDeliveryInfoDict(TypedDict):
    last_status: NotRequired[LastStatusConfigStreamDeliveryInfoOrStr]
    last_error_code: NotRequired[str]
    last_error_message: NotRequired[str]
    last_status_change_time: NotRequired[RFC3339DateTime]
