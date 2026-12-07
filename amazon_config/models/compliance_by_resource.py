from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance import Compliance, ComplianceDict


class ComplianceByResource(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the Amazon Web Services resource that was evaluated."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the Amazon Web Services resource that was evaluated."""

    compliance: Optional[Compliance] = Field(default=UNSET, alias="Compliance")


class ComplianceByResourceDict(TypedDict):
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    compliance: NotRequired[ComplianceDict]
