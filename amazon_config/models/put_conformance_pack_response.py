from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutConformancePackResponse(SdkBaseModel):
    conformance_pack_arn: Optional[str] = Field(default=UNSET, alias="ConformancePackArn")
    """ARN of the conformance pack."""


class PutConformancePackResponseDict(TypedDict):
    conformance_pack_arn: NotRequired[str]
