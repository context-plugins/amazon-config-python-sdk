from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_recorder import ConfigurationRecorder, ConfigurationRecorderDict
from .tag_model import TagModel, TagModelDict


class PutConfigurationRecorderRequest(SdkBaseModel):
    configuration_recorder: ConfigurationRecorder = Field(alias="ConfigurationRecorder")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the customer managed configuration recorder. Each tag consists of a key and an optional value, both
    of which you define."""


class PutConfigurationRecorderRequestDict(TypedDict):
    configuration_recorder: ConfigurationRecorderDict
    tags: NotRequired[list[TagModelDict]]
