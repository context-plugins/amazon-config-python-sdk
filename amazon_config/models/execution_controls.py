from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_controls import SsmControls, SsmControlsDict


class ExecutionControls(SdkBaseModel):
    ssm_controls: Optional[SsmControls] = Field(default=UNSET, alias="SsmControls")


class ExecutionControlsDict(TypedDict):
    ssm_controls: NotRequired[SsmControlsDict]
