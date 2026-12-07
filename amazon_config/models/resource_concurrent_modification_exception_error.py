from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceConcurrentModificationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceConcurrentModificationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
