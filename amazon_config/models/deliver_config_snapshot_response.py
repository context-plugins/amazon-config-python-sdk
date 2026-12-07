from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeliverConfigSnapshotResponse(SdkBaseModel):
    config_snapshot_id: Optional[str] = Field(default=UNSET, alias="configSnapshotId")
    """The ID of the snapshot that is being created."""


class DeliverConfigSnapshotResponseDict(TypedDict):
    config_snapshot_id: NotRequired[str]
