from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_exception import RemediationException, RemediationExceptionDict


class DescribeRemediationExceptionsResponse(SdkBaseModel):
    remediation_exceptions: Optional[list[RemediationException]] = Field(default=UNSET, alias="RemediationExceptions")
    """Returns a list of remediation exception objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class DescribeRemediationExceptionsResponseDict(TypedDict):
    remediation_exceptions: NotRequired[list[RemediationExceptionDict]]
    next_token: NotRequired[str]
