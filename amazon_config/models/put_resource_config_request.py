from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourceConfigRequest(SdkBaseModel):
    resource_type: str = Field(alias="ResourceType")
    """The type of the resource. The custom resource type must be registered with CloudFormation. You cannot use the
    organization names “amzn”, “amazon”, “alexa”, “custom” with custom resource types. It is the first part of the
    ResourceType up to the first ::."""

    schema_version_id: str = Field(alias="SchemaVersionId")
    """Version of the schema registered for the ResourceType in CloudFormation."""

    resource_id: str = Field(alias="ResourceId")
    """Unique identifier of the resource."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """Name of the resource."""

    configuration: str = Field(alias="Configuration")
    """The configuration object of the resource in valid JSON format. It must match the schema registered with
    CloudFormation. The configuration JSON must not exceed 64 KB."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the resource. This field is not to be confused with the Amazon Web Services-wide tag feature
    for Amazon Web Services resources. Tags for PutResourceConfig are tags that you supply for the configuration items
    of your custom resources."""


class PutResourceConfigRequestDict(TypedDict):
    resource_type: str
    schema_version_id: str
    resource_id: str
    resource_name: NotRequired[str]
    configuration: str
    tags: NotRequired[dict[str, str]]
