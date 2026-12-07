from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_recorder_status import ConfigurationRecorderStatus, ConfigurationRecorderStatusDict


class DescribeConfigurationRecorderStatusResponse(SdkBaseModel):
    configuration_recorders_status: Optional[list[ConfigurationRecorderStatus]] = Field(
        default=UNSET, alias="ConfigurationRecordersStatus"
    )
    """A list that contains status of the specified recorders."""


class DescribeConfigurationRecorderStatusResponseDict(TypedDict):
    configuration_recorders_status: NotRequired[list[ConfigurationRecorderStatusDict]]
