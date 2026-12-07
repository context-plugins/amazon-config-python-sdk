from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutThirdPartyServiceLinkedConfigurationRecorderResponse(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the specified configuration recorder."""

    name: str = Field(alias="Name")
    """The name of the specified configuration recorder."""


class PutThirdPartyServiceLinkedConfigurationRecorderResponseDict(TypedDict):
    arn: str
    name: str
