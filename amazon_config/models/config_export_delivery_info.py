from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_status import LastStatusOrStr


class ConfigExportDeliveryInfo(SdkBaseModel):
    last_status: Optional[LastStatusOrStr] = Field(default=UNSET, alias="lastStatus")
    """Status of the last attempted delivery."""

    last_error_code: Optional[str] = Field(default=UNSET, alias="lastErrorCode")
    """The error code from the last attempted delivery."""

    last_error_message: Optional[str] = Field(default=UNSET, alias="lastErrorMessage")
    """The error message from the last attempted delivery."""

    last_attempt_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAttemptTime")
    """The time of the last attempted delivery."""

    last_successful_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSuccessfulTime")
    """The time of the last successful delivery."""

    next_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="nextDeliveryTime")
    """The time that the next delivery occurs."""


class ConfigExportDeliveryInfoDict(TypedDict):
    last_status: NotRequired[LastStatusOrStr]
    last_error_code: NotRequired[str]
    last_error_message: NotRequired[str]
    last_attempt_time: NotRequired[RFC3339DateTime]
    last_successful_time: NotRequired[RFC3339DateTime]
    next_delivery_time: NotRequired[RFC3339DateTime]
