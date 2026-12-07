from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_remediation_execution_step import StateRemediationExecutionStepOrStr


class RemediationExecutionStep(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The details of the step."""

    state: Optional[StateRemediationExecutionStepOrStr] = Field(default=UNSET, alias="State")
    """The valid status of the step."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message if the step was interrupted during execution."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the step started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopTime")
    """The time when the step stopped."""


class RemediationExecutionStepDict(TypedDict):
    name: NotRequired[str]
    state: NotRequired[StateRemediationExecutionStepOrStr]
    error_message: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
