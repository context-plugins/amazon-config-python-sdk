from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePendingAggregationRequestRequest(SdkBaseModel):
    requester_account_id: str = Field(alias="RequesterAccountId")
    """The 12-digit account ID of the account requesting to aggregate data."""

    requester_aws_region: str = Field(alias="RequesterAwsRegion")
    """The region requesting to aggregate data."""


class DeletePendingAggregationRequestRequestDict(TypedDict):
    requester_account_id: str
    requester_aws_region: str
