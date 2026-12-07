from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_execution_status import RemediationExecutionStatus, RemediationExecutionStatusDict


class DescribeRemediationExecutionStatusResponse(SdkBaseModel):
    remediation_execution_statuses: Optional[list[RemediationExecutionStatus]] = Field(
        default=UNSET, alias="RemediationExecutionStatuses"
    )
    """Returns a list of remediation execution statuses objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeRemediationExecutionStatusResponseDict(TypedDict):
    remediation_execution_statuses: NotRequired[list[RemediationExecutionStatusDict]]
    next_token: NotRequired[str]
