from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configuration_recorder import ConfigurationRecorder, ConfigurationRecorderDict


class DisassociateResourceTypesResponse(SdkBaseModel):
    configuration_recorder: ConfigurationRecorder = Field(alias="ConfigurationRecorder")


class DisassociateResourceTypesResponseDict(TypedDict):
    configuration_recorder: ConfigurationRecorderDict
