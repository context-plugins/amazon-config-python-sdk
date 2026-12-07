from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_input_parameter import ConformancePackInputParameter, ConformancePackInputParameterDict
from .tag_model import TagModel, TagModelDict


class PutOrganizationConformancePackRequest(SdkBaseModel):
    organization_conformance_pack_name: str = Field(alias="OrganizationConformancePackName")
    """Name of the organization conformance pack you want to create."""

    template_s3_uri: Optional[str] = Field(default=UNSET, alias="TemplateS3Uri")
    """Location of file containing the template body. The uri must point to the conformance pack template (max size: 300
    KB). You must have access to read Amazon S3 bucket. In addition, in order to ensure a successful deployment, the
    template object must not be in an archived storage class if this parameter is passed."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """A string that contains the full conformance pack template body. Structure containing the template body with a
    minimum length of 1 byte and a maximum length of 51,200 bytes."""

    delivery_s3_bucket: Optional[str] = Field(default=UNSET, alias="DeliveryS3Bucket")
    """The name of the Amazon S3 bucket where Config stores conformance pack templates. This field is optional. If used,
    it must be prefixed with awsconfigconforms."""

    delivery_s3_key_prefix: Optional[str] = Field(default=UNSET, alias="DeliveryS3KeyPrefix")
    """The prefix for the Amazon S3 bucket. This field is optional."""

    conformance_pack_input_parameters: Optional[list[ConformancePackInputParameter]] = Field(
        default=UNSET, alias="ConformancePackInputParameters"
    )
    """A list of ConformancePackInputParameter objects."""

    excluded_accounts: Optional[list[str]] = Field(default=UNSET, alias="ExcludedAccounts")
    """A list of Amazon Web Services accounts to be excluded from an organization conformance pack while deploying a
    conformance pack."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the organization conformance pack. Each tag consists of a key and an optional value, both of which
    you define."""


class PutOrganizationConformancePackRequestDict(TypedDict):
    organization_conformance_pack_name: str
    template_s3_uri: NotRequired[str]
    template_body: NotRequired[str]
    delivery_s3_bucket: NotRequired[str]
    delivery_s3_key_prefix: NotRequired[str]
    conformance_pack_input_parameters: NotRequired[list[ConformancePackInputParameterDict]]
    excluded_accounts: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
