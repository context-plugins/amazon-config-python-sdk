from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConformancePackRequest(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack you want to delete."""


class DeleteConformancePackRequestDict(TypedDict):
    conformance_pack_name: str
