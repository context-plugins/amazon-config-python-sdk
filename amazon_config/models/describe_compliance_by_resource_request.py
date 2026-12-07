from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_variant_ihvuir import ComplianceTypeVariantIhvuirOrStr


class DescribeComplianceByResourceRequest(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The types of Amazon Web Services resources for which you want compliance information (for example,
    AWS::EC2::Instance). For this operation, you can specify that the resource type is an Amazon Web Services account by
    specifying AWS::::Account."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the Amazon Web Services resource for which you want compliance information. You can specify only one
    resource ID. If you specify a resource ID, you must also specify a type for ResourceType."""

    compliance_types: Optional[list[ComplianceTypeVariantIhvuirOrStr]] = Field(default=UNSET, alias="ComplianceTypes")
    """Filters the results by compliance."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluation results returned on each page. The default is 10. You cannot specify a number
    greater than 100. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeComplianceByResourceRequestDict(TypedDict):
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    compliance_types: NotRequired[list[ComplianceTypeVariantIhvuirOrStr]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
