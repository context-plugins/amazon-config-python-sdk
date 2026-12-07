from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartConfigurationRecorderRequest(SdkBaseModel):
    configuration_recorder_name: str = Field(alias="ConfigurationRecorderName")
    """The name of the customer managed configuration recorder that you want to start."""


class StartConfigurationRecorderRequestDict(TypedDict):
    configuration_recorder_name: str
