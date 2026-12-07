from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConfigurationRecorderRequest(SdkBaseModel):
    configuration_recorder_name: str = Field(alias="ConfigurationRecorderName")
    """The name of the customer managed configuration recorder that you want to delete. You can retrieve the name of
    your configuration recorders by using the DescribeConfigurationRecorders operation."""


class DeleteConfigurationRecorderRequestDict(TypedDict):
    configuration_recorder_name: str
