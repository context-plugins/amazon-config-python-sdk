from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterValueExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Error executing the command"""


class InvalidParameterValueExceptionErrorDict(TypedDict):
    message: NotRequired[str]
