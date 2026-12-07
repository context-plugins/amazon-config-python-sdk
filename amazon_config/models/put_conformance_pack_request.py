from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_input_parameter import ConformancePackInputParameter, ConformancePackInputParameterDict
from .tag_model import TagModel, TagModelDict
from .template_ssm_document_details import TemplateSsmDocumentDetails, TemplateSsmDocumentDetailsDict


class PutConformancePackRequest(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """The unique name of the conformance pack you want to deploy."""

    template_s3_uri: Optional[str] = Field(default=UNSET, alias="TemplateS3Uri")
    """The location of the file containing the template body (s3://bucketname/prefix). The uri must point to a
    conformance pack template (max size: 300 KB) that is located in an Amazon S3 bucket in the same Region as the
    conformance pack. You must have access to read Amazon S3 bucket. In addition, in order to ensure a successful
    deployment, the template object must not be in an archived storage class if this parameter is passed."""

    template_body: Optional[str] = Field(default=UNSET, alias="TemplateBody")
    """A string that contains the full conformance pack template body. The structure containing the template body has a
    minimum length of 1 byte and a maximum length of 51,200 bytes. You can use a YAML template with two resource types:
    Config rule (AWS::Config::ConfigRule) and remediation action (AWS::Config::RemediationConfiguration)."""

    delivery_s3_bucket: Optional[str] = Field(default=UNSET, alias="DeliveryS3Bucket")
    """The name of the Amazon S3 bucket where Config stores conformance pack templates. This field is optional."""

    delivery_s3_key_prefix: Optional[str] = Field(default=UNSET, alias="DeliveryS3KeyPrefix")
    """The prefix for the Amazon S3 bucket. This field is optional."""

    conformance_pack_input_parameters: Optional[list[ConformancePackInputParameter]] = Field(
        default=UNSET, alias="ConformancePackInputParameters"
    )
    """A list of ConformancePackInputParameter objects."""

    template_ssm_document_details: Optional[TemplateSsmDocumentDetails] = Field(
        default=UNSET, alias="TemplateSSMDocumentDetails"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the conformance pack. Each tag consists of a key and an optional value, both of which you define."""


class PutConformancePackRequestDict(TypedDict):
    conformance_pack_name: str
    template_s3_uri: NotRequired[str]
    template_body: NotRequired[str]
    delivery_s3_bucket: NotRequired[str]
    delivery_s3_key_prefix: NotRequired[str]
    conformance_pack_input_parameters: NotRequired[list[ConformancePackInputParameterDict]]
    template_ssm_document_details: NotRequired[TemplateSsmDocumentDetailsDict]
    tags: NotRequired[list[TagModelDict]]
