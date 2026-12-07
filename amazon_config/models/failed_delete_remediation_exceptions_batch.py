from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_exception_resource_key import RemediationExceptionResourceKey, RemediationExceptionResourceKeyDict


class FailedDeleteRemediationExceptionsBatch(SdkBaseModel):
    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Returns a failure message for delete remediation exception. For example, Config creates an exception due to an
    internal error."""

    failed_items: Optional[list[RemediationExceptionResourceKey]] = Field(default=UNSET, alias="FailedItems")
    """Returns remediation exception resource key object of the failed items."""


class FailedDeleteRemediationExceptionsBatchDict(TypedDict):
    failure_message: NotRequired[str]
    failed_items: NotRequired[list[RemediationExceptionResourceKeyDict]]
