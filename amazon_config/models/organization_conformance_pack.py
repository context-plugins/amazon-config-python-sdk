from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .conformance_pack_input_parameter import ConformancePackInputParameter, ConformancePackInputParameterDict


class OrganizationConformancePack(SdkBaseModel):
    organization_conformance_pack_name: str = Field(alias="OrganizationConformancePackName")
    """The name you assign to an organization conformance pack."""

    organization_conformance_pack_arn: str = Field(alias="OrganizationConformancePackArn")
    """Amazon Resource Name (ARN) of organization conformance pack."""

    delivery_s3_bucket: Optional[str] = Field(default=UNSET, alias="DeliveryS3Bucket")
    """The name of the Amazon S3 bucket where Config stores conformance pack templates. This field is optional."""

    delivery_s3_key_prefix: Optional[str] = Field(default=UNSET, alias="DeliveryS3KeyPrefix")
    """Any folder structure you want to add to an Amazon S3 bucket. This field is optional."""

    conformance_pack_input_parameters: Optional[list[ConformancePackInputParameter]] = Field(
        default=UNSET, alias="ConformancePackInputParameters"
    )
    """A list of ConformancePackInputParameter objects."""

    excluded_accounts: Optional[list[str]] = Field(default=UNSET, alias="ExcludedAccounts")
    """A comma-separated list of accounts excluded from organization conformance pack."""

    last_update_time: RFC3339DateTime = Field(alias="LastUpdateTime")
    """Last time when organization conformation pack was updated."""


class OrganizationConformancePackDict(TypedDict):
    organization_conformance_pack_name: str
    organization_conformance_pack_arn: str
    delivery_s3_bucket: NotRequired[str]
    delivery_s3_key_prefix: NotRequired[str]
    conformance_pack_input_parameters: NotRequired[list[ConformancePackInputParameterDict]]
    excluded_accounts: NotRequired[list[str]]
    last_update_time: RFC3339DateTime
