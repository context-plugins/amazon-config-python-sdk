from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationAggregationSource(SdkBaseModel):
    role_arn: str = Field(alias="RoleArn")
    """ARN of the IAM role used to retrieve Amazon Web Services Organization details associated with the aggregator
    account."""

    aws_regions: Optional[list[str]] = Field(default=UNSET, alias="AwsRegions")
    """The source regions being aggregated."""

    all_aws_regions: Optional[bool] = Field(default=UNSET, alias="AllAwsRegions")
    """If true, aggregate existing Config regions and future regions."""


class OrganizationAggregationSourceDict(TypedDict):
    role_arn: str
    aws_regions: NotRequired[list[str]]
    all_aws_regions: NotRequired[bool]
