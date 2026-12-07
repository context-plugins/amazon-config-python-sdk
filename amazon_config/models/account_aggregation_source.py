from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountAggregationSource(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """The 12-digit account ID of the account being aggregated."""

    all_aws_regions: Optional[bool] = Field(default=UNSET, alias="AllAwsRegions")
    """If true, aggregate existing Config regions and future regions."""

    aws_regions: Optional[list[str]] = Field(default=UNSET, alias="AwsRegions")
    """The source regions being aggregated."""


class AccountAggregationSourceDict(TypedDict):
    account_ids: list[str]
    all_aws_regions: NotRequired[bool]
    aws_regions: NotRequired[list[str]]
