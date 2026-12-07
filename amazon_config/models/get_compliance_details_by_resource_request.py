from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_variant_ihvuir import ComplianceTypeVariantIhvuirOrStr


class GetComplianceDetailsByResourceRequest(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the Amazon Web Services resource for which you want compliance information."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the Amazon Web Services resource for which you want compliance information."""

    compliance_types: Optional[list[ComplianceTypeVariantIhvuirOrStr]] = Field(default=UNSET, alias="ComplianceTypes")
    """Filters the results by compliance. INSUFFICIENT_DATA is a valid ComplianceType that is returned when an Config
    rule cannot be evaluated. However, INSUFFICIENT_DATA cannot be used as a ComplianceType for filtering results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""

    resource_evaluation_id: Optional[str] = Field(default=UNSET, alias="ResourceEvaluationId")
    """The unique ID of Amazon Web Services resource execution for which you want to retrieve evaluation results. You
    need to only provide either a ResourceEvaluationID or a ResourceID and ResourceType."""


class GetComplianceDetailsByResourceRequestDict(TypedDict):
    resource_type: NotRequired[str]
    resource_id: NotRequired[str]
    compliance_types: NotRequired[list[ComplianceTypeVariantIhvuirOrStr]]
    next_token: NotRequired[str]
    resource_evaluation_id: NotRequired[str]
