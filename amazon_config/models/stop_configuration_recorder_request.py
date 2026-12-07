from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopConfigurationRecorderRequest(SdkBaseModel):
    configuration_recorder_name: str = Field(alias="ConfigurationRecorderName")
    """The name of the customer managed configuration recorder that you want to stop."""


class StopConfigurationRecorderRequestDict(TypedDict):
    configuration_recorder_name: str
