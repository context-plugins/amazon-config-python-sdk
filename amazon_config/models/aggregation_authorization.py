from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AggregationAuthorization(SdkBaseModel):
    aggregation_authorization_arn: Optional[str] = Field(default=UNSET, alias="AggregationAuthorizationArn")
    """The Amazon Resource Name (ARN) of the aggregation object."""

    authorized_account_id: Optional[str] = Field(default=UNSET, alias="AuthorizedAccountId")
    """The 12-digit account ID of the account authorized to aggregate data."""

    authorized_aws_region: Optional[str] = Field(default=UNSET, alias="AuthorizedAwsRegion")
    """The region authorized to collect aggregated data."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time stamp when the aggregation authorization was created."""


class AggregationAuthorizationDict(TypedDict):
    aggregation_authorization_arn: NotRequired[str]
    authorized_account_id: NotRequired[str]
    authorized_aws_region: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
