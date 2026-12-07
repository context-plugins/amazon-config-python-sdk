from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NoSuchRemediationExceptionException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Error executing the command"""


class NoSuchRemediationExceptionExceptionDict(TypedDict):
    message: NotRequired[str]
