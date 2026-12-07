from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.conformance_pack_state import ConformancePackStateOrStr


class ConformancePackStatusDetail(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    conformance_pack_id: str = Field(alias="ConformancePackId")
    """ID of the conformance pack."""

    conformance_pack_arn: str = Field(alias="ConformancePackArn")
    """Amazon Resource Name (ARN) of comformance pack."""

    conformance_pack_state: ConformancePackStateOrStr = Field(alias="ConformancePackState")
    """Indicates deployment status of conformance pack. Config sets the state of the conformance pack to:
    CREATE_IN_PROGRESS when a conformance pack creation is in progress for an account. CREATE_COMPLETE when a
    conformance pack has been successfully created in your account. CREATE_FAILED when a conformance pack creation
    failed in your account. DELETE_IN_PROGRESS when a conformance pack deletion is in progress. DELETE_FAILED when a
    conformance pack deletion failed in your account."""

    stack_arn: str = Field(alias="StackArn")
    """Amazon Resource Name (ARN) of CloudFormation stack."""

    conformance_pack_status_reason: Optional[str] = Field(default=UNSET, alias="ConformancePackStatusReason")
    """The reason of conformance pack creation failure."""

    last_update_requested_time: RFC3339DateTime = Field(alias="LastUpdateRequestedTime")
    """Last time when conformation pack creation and update was requested."""

    last_update_completed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateCompletedTime")
    """Last time when conformation pack creation and update was successful."""


class ConformancePackStatusDetailDict(TypedDict):
    conformance_pack_name: str
    conformance_pack_id: str
    conformance_pack_arn: str
    conformance_pack_state: ConformancePackStateOrStr
    stack_arn: str
    conformance_pack_status_reason: NotRequired[str]
    last_update_requested_time: RFC3339DateTime
    last_update_completed_time: NotRequired[RFC3339DateTime]
