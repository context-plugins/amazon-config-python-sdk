from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_configuration_schema_type import ResourceConfigurationSchemaTypeOrStr


class ResourceDetails(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """A unique resource ID for an evaluation."""

    resource_type: str = Field(alias="ResourceType")
    """The type of resource being evaluated."""

    resource_configuration: str = Field(alias="ResourceConfiguration")
    """The resource definition to be evaluated as per the resource configuration schema type."""

    resource_configuration_schema_type: Optional[ResourceConfigurationSchemaTypeOrStr] = Field(
        default=UNSET, alias="ResourceConfigurationSchemaType"
    )
    """The schema type of the resource configuration. You can find the Resource type schema, or CFN_RESOURCE_SCHEMA, in
    "Amazon Web Services public extensions" within the CloudFormation registry or with the following CLI commmand: aws
    cloudformation describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing
    extensions through the CloudFormation registry and Amazon Web Services resource and property types reference in the
    CloudFormation User Guide."""


class ResourceDetailsDict(TypedDict):
    resource_id: str
    resource_type: str
    resource_configuration: str
    resource_configuration_schema_type: NotRequired[ResourceConfigurationSchemaTypeOrStr]
