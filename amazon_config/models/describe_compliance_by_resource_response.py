from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_by_resource import ComplianceByResource, ComplianceByResourceDict


class DescribeComplianceByResourceResponse(SdkBaseModel):
    compliance_by_resources: Optional[list[ComplianceByResource]] = Field(default=UNSET, alias="ComplianceByResources")
    """Indicates whether the specified Amazon Web Services resource complies with all of the Config rules that evaluate
    it."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class DescribeComplianceByResourceResponseDict(TypedDict):
    compliance_by_resources: NotRequired[list[ComplianceByResourceDict]]
    next_token: NotRequired[str]
