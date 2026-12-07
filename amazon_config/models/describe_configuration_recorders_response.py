from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_recorder import ConfigurationRecorder, ConfigurationRecorderDict


class DescribeConfigurationRecordersResponse(SdkBaseModel):
    configuration_recorders: Optional[list[ConfigurationRecorder]] = Field(
        default=UNSET, alias="ConfigurationRecorders"
    )
    """A list that contains the descriptions of the specified configuration recorders."""


class DescribeConfigurationRecordersResponseDict(TypedDict):
    configuration_recorders: NotRequired[list[ConfigurationRecorderDict]]
