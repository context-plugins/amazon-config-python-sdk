from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_exception import RemediationException, RemediationExceptionDict


class FailedRemediationExceptionBatch(SdkBaseModel):
    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Returns a failure message. For example, the auto-remediation has failed."""

    failed_items: Optional[list[RemediationException]] = Field(default=UNSET, alias="FailedItems")
    """Returns remediation exception resource key object of the failed items."""


class FailedRemediationExceptionBatchDict(TypedDict):
    failure_message: NotRequired[str]
    failed_items: NotRequired[list[RemediationExceptionDict]]
