from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComplianceContributorCount(SdkBaseModel):
    capped_count: Optional[int] = Field(default=UNSET, alias="CappedCount")
    """The number of Amazon Web Services resources or Config rules responsible for the current compliance of the
    item."""

    cap_exceeded: Optional[bool] = Field(default=UNSET, alias="CapExceeded")
    """Indicates whether the maximum count is reached."""


class ComplianceContributorCountDict(TypedDict):
    capped_count: NotRequired[int]
    cap_exceeded: NotRequired[bool]
