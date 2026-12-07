from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceConfigurationSchemaType(str, Enum):
    """The schema type of the resource configuration. You can find the Resource type schema, or CFN_RESOURCE_SCHEMA, in
    "Amazon Web Services public extensions" within the CloudFormation registry or with the following CLI commmand: aws
    cloudformation describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing
    extensions through the CloudFormation registry and Amazon Web Services resource and property types reference in the
    CloudFormation User Guide."""

    CFN_RESOURCE_SCHEMA = "CFN_RESOURCE_SCHEMA"

    __str__ = str.__str__


ResourceConfigurationSchemaTypeOrStr: TypeAlias = Annotated[
    ResourceConfigurationSchemaType | str, open_enum_validator(ResourceConfigurationSchemaType)
]
