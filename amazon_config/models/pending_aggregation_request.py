from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PendingAggregationRequest(SdkBaseModel):
    requester_account_id: Optional[str] = Field(default=UNSET, alias="RequesterAccountId")
    """The 12-digit account ID of the account requesting to aggregate data."""

    requester_aws_region: Optional[str] = Field(default=UNSET, alias="RequesterAwsRegion")
    """The region requesting to aggregate data."""


class PendingAggregationRequestDict(TypedDict):
    requester_account_id: NotRequired[str]
    requester_aws_region: NotRequired[str]
