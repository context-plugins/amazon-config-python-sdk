from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_type_variant_rnfxzq import ResourceTypeVariantRnfxzqOrStr


class DisassociateResourceTypesRequest(SdkBaseModel):
    configuration_recorder_arn: str = Field(alias="ConfigurationRecorderArn")
    """The Amazon Resource Name (ARN) of the specified configuration recorder."""

    resource_types: list[ResourceTypeVariantRnfxzqOrStr] = Field(alias="ResourceTypes")
    """The list of resource types you want to remove from the recording group of the specified configuration
    recorder."""


class DisassociateResourceTypesRequestDict(TypedDict):
    configuration_recorder_arn: str
    resource_types: list[ResourceTypeVariantRnfxzqOrStr]
