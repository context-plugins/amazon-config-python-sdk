from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdempotentParameterMismatchError(SdkBaseModel):
    message: Optional[str] = UNSET


class IdempotentParameterMismatchErrorDict(TypedDict):
    message: NotRequired[str]
