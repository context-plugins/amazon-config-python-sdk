from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutOrganizationConformancePackResponse(SdkBaseModel):
    organization_conformance_pack_arn: Optional[str] = Field(default=UNSET, alias="OrganizationConformancePackArn")
    """ARN of the organization conformance pack."""


class PutOrganizationConformancePackResponseDict(TypedDict):
    organization_conformance_pack_arn: NotRequired[str]
