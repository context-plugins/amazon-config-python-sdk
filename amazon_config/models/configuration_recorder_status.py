from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_status_configuration_recorder_status import LastStatusConfigurationRecorderStatusOrStr


class ConfigurationRecorderStatus(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the configuration recorder."""

    name: Optional[str] = UNSET
    """The name of the configuration recorder."""

    last_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStartTime")
    """The time the recorder was last started."""

    last_stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStopTime")
    """The time the recorder was last stopped."""

    recording: Optional[bool] = UNSET
    """Specifies whether or not the recorder is currently recording."""

    last_status: Optional[LastStatusConfigurationRecorderStatusOrStr] = Field(default=UNSET, alias="lastStatus")
    """The status of the latest recording event processed by the recorder."""

    last_error_code: Optional[str] = Field(default=UNSET, alias="lastErrorCode")
    """The latest error code from when the recorder last failed."""

    last_error_message: Optional[str] = Field(default=UNSET, alias="lastErrorMessage")
    """The latest error message from when the recorder last failed."""

    last_status_change_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChangeTime")
    """The time of the latest change in status of an recording event processed by the recorder."""

    service_principal: Optional[str] = Field(default=UNSET, alias="servicePrincipal")
    """For service-linked configuration recorders, the service principal of the linked Amazon Web Services service."""


class ConfigurationRecorderStatusDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    last_start_time: NotRequired[RFC3339DateTime]
    last_stop_time: NotRequired[RFC3339DateTime]
    recording: NotRequired[bool]
    last_status: NotRequired[LastStatusConfigurationRecorderStatusOrStr]
    last_error_code: NotRequired[str]
    last_error_message: NotRequired[str]
    last_status_change_time: NotRequired[RFC3339DateTime]
    service_principal: NotRequired[str]
