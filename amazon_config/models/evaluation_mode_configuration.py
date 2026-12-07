from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr


class EvaluationModeConfiguration(SdkBaseModel):
    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """The mode of an evaluation. The valid values are Detective or Proactive."""


class EvaluationModeConfigurationDict(TypedDict):
    mode: NotRequired[ModeOrStr]
