from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidNextTokenException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Error executing the command"""


class InvalidNextTokenExceptionDict(TypedDict):
    message: NotRequired[str]
