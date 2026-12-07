from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetComplianceSummaryByResourceTypeRequest(SdkBaseModel):
    resource_types: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypes")
    """Specify one or more resource types to get the number of resources that are compliant and the number that are
    noncompliant for each resource type. For this request, you can specify an Amazon Web Services resource type such as
    AWS::EC2::Instance. You can specify that the resource type is an Amazon Web Services account by specifying
    AWS::::Account."""


class GetComplianceSummaryByResourceTypeRequestDict(TypedDict):
    resource_types: NotRequired[list[str]]
