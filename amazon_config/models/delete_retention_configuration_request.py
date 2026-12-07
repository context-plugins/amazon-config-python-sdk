from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRetentionConfigurationRequest(SdkBaseModel):
    retention_configuration_name: str = Field(alias="RetentionConfigurationName")
    """The name of the retention configuration to delete."""


class DeleteRetentionConfigurationRequestDict(TypedDict):
    retention_configuration_name: str
