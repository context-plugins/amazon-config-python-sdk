from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr
from .remediation_execution_step import RemediationExecutionStep, RemediationExecutionStepDict
from .resource_key import ResourceKey, ResourceKeyDict


class RemediationExecutionStatus(SdkBaseModel):
    resource_key: Optional[ResourceKey] = Field(default=UNSET, alias="ResourceKey")
    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """ENUM of the values."""

    step_details: Optional[list[RemediationExecutionStep]] = Field(default=UNSET, alias="StepDetails")
    """Details of every step."""

    invocation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InvocationTime")
    """Start time when the remediation was executed."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time when the remediation execution was last updated."""


class RemediationExecutionStatusDict(TypedDict):
    resource_key: NotRequired[ResourceKeyDict]
    state: NotRequired[StateOrStr]
    step_details: NotRequired[list[RemediationExecutionStepDict]]
    invocation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
