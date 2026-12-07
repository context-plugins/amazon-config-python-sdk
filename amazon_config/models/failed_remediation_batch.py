from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_configuration import RemediationConfiguration, RemediationConfigurationDict


class FailedRemediationBatch(SdkBaseModel):
    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """Returns a failure message. For example, the resource is already compliant."""

    failed_items: Optional[list[RemediationConfiguration]] = Field(default=UNSET, alias="FailedItems")
    """Returns remediation configurations of the failed items."""


class FailedRemediationBatchDict(TypedDict):
    failure_message: NotRequired[str]
    failed_items: NotRequired[list[RemediationConfigurationDict]]
