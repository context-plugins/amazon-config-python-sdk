from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteOrganizationConformancePackRequest(SdkBaseModel):
    organization_conformance_pack_name: str = Field(alias="OrganizationConformancePackName")
    """The name of organization conformance pack that you want to delete."""


class DeleteOrganizationConformancePackRequestDict(TypedDict):
    organization_conformance_pack_name: str
