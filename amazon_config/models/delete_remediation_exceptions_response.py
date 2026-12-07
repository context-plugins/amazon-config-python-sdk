from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_delete_remediation_exceptions_batch import (
    FailedDeleteRemediationExceptionsBatch,
    FailedDeleteRemediationExceptionsBatchDict,
)


class DeleteRemediationExceptionsResponse(SdkBaseModel):
    failed_batches: Optional[list[FailedDeleteRemediationExceptionsBatch]] = Field(default=UNSET, alias="FailedBatches")
    """Returns a list of failed delete remediation exceptions batch objects. Each object in the batch consists of a list
    of failed items and failure messages."""


class DeleteRemediationExceptionsResponseDict(TypedDict):
    failed_batches: NotRequired[list[FailedDeleteRemediationExceptionsBatchDict]]
