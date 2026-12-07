from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_key import ResourceKey, ResourceKeyDict


class StartRemediationExecutionResponse(SdkBaseModel):
    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Returns a failure message. For example, the resource is already compliant."""

    failed_items: Optional[list[ResourceKey]] = Field(default=UNSET, alias="FailedItems")
    """For resources that have failed to start execution, the API returns a resource key object."""


class StartRemediationExecutionResponseDict(TypedDict):
    failure_message: NotRequired[str]
    failed_items: NotRequired[list[ResourceKeyDict]]
