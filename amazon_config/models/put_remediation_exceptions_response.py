from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_remediation_exception_batch import FailedRemediationExceptionBatch, FailedRemediationExceptionBatchDict


class PutRemediationExceptionsResponse(SdkBaseModel):
    failed_batches: Optional[list[FailedRemediationExceptionBatch]] = Field(default=UNSET, alias="FailedBatches")
    """Returns a list of failed remediation exceptions batch objects. Each object in the batch consists of a list of
    failed items and failure messages."""


class PutRemediationExceptionsResponseDict(TypedDict):
    failed_batches: NotRequired[list[FailedRemediationExceptionBatchDict]]
