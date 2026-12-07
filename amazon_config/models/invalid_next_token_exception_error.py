from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidNextTokenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Error executing the command"""


class InvalidNextTokenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
