from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutAggregationAuthorizationRequest(SdkBaseModel):
    authorized_account_id: str = Field(alias="AuthorizedAccountId")
    """The 12-digit account ID of the account authorized to aggregate data."""

    authorized_aws_region: str = Field(alias="AuthorizedAwsRegion")
    """The region authorized to collect aggregated data."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """An array of tag object."""


class PutAggregationAuthorizationRequestDict(TypedDict):
    authorized_account_id: str
    authorized_aws_region: str
    tags: NotRequired[list[TagModelDict]]
