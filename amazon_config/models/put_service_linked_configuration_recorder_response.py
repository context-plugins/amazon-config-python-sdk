from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutServiceLinkedConfigurationRecorderResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the specified configuration recorder."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the specified configuration recorder. For service-linked configuration recorders, Config
    automatically assigns a name that has the prefix "AWSConfigurationRecorderFor" to the new service-linked
    configuration recorder."""


class PutServiceLinkedConfigurationRecorderResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
