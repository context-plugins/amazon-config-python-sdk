from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .conformance_pack_input_parameter import ConformancePackInputParameter, ConformancePackInputParameterDict
from .template_ssm_document_details import TemplateSsmDocumentDetails, TemplateSsmDocumentDetailsDict


class ConformancePackDetail(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    conformance_pack_arn: str = Field(alias="ConformancePackArn")
    """Amazon Resource Name (ARN) of the conformance pack."""

    conformance_pack_id: str = Field(alias="ConformancePackId")
    """ID of the conformance pack."""

    delivery_s3_bucket: Optional[str] = Field(default=UNSET, alias="DeliveryS3Bucket")
    """The name of the Amazon S3 bucket where Config stores conformance pack templates. This field is optional."""

    delivery_s3_key_prefix: Optional[str] = Field(default=UNSET, alias="DeliveryS3KeyPrefix")
    """The prefix for the Amazon S3 bucket. This field is optional."""

    conformance_pack_input_parameters: Optional[list[ConformancePackInputParameter]] = Field(
        default=UNSET, alias="ConformancePackInputParameters"
    )
    """A list of ConformancePackInputParameter objects."""

    last_update_requested_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateRequestedTime")
    """The last time a conformation pack update was requested."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The Amazon Web Services service that created the conformance pack."""

    template_ssm_document_details: Optional[TemplateSsmDocumentDetails] = Field(
        default=UNSET, alias="TemplateSSMDocumentDetails"
    )


class ConformancePackDetailDict(TypedDict):
    conformance_pack_name: str
    conformance_pack_arn: str
    conformance_pack_id: str
    delivery_s3_bucket: NotRequired[str]
    delivery_s3_key_prefix: NotRequired[str]
    conformance_pack_input_parameters: NotRequired[list[ConformancePackInputParameterDict]]
    last_update_requested_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    template_ssm_document_details: NotRequired[TemplateSsmDocumentDetailsDict]
