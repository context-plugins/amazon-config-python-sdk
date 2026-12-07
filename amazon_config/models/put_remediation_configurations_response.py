from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_remediation_batch import FailedRemediationBatch, FailedRemediationBatchDict


class PutRemediationConfigurationsResponse(SdkBaseModel):
    failed_batches: Optional[list[FailedRemediationBatch]] = Field(default=UNSET, alias="FailedBatches")
    """Returns a list of failed remediation batch objects."""


class PutRemediationConfigurationsResponseDict(TypedDict):
    failed_batches: NotRequired[list[FailedRemediationBatchDict]]
