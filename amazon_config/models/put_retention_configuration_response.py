from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retention_configuration import RetentionConfiguration, RetentionConfigurationDict


class PutRetentionConfigurationResponse(SdkBaseModel):
    retention_configuration: Optional[RetentionConfiguration] = Field(default=UNSET, alias="RetentionConfiguration")


class PutRetentionConfigurationResponseDict(TypedDict):
    retention_configuration: NotRequired[RetentionConfigurationDict]
