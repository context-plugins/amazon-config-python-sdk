from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAggregationAuthorizationRequest(SdkBaseModel):
    authorized_account_id: str = Field(alias="AuthorizedAccountId")
    """The 12-digit account ID of the account authorized to aggregate data."""

    authorized_aws_region: str = Field(alias="AuthorizedAwsRegion")
    """The region authorized to collect aggregated data."""


class DeleteAggregationAuthorizationRequestDict(TypedDict):
    authorized_account_id: str
    authorized_aws_region: str
