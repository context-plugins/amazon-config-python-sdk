from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_contributor_count import ComplianceContributorCount, ComplianceContributorCountDict
from .enums.compliance_type import ComplianceTypeOrStr


class Compliance(SdkBaseModel):
    compliance_type: Optional[ComplianceTypeOrStr] = Field(default=UNSET, alias="ComplianceType")
    """Indicates whether an Amazon Web Services resource or Config rule is compliant. A resource is compliant if it
    complies with all of the Config rules that evaluate it. A resource is noncompliant if it does not comply with one or
    more of these rules. A rule is compliant if all of the resources that the rule evaluates comply with it. A rule is
    noncompliant if any of these resources do not comply. Config returns the INSUFFICIENT_DATA value when no evaluation
    results are available for the Amazon Web Services resource or Config rule. For the Compliance data type, Config
    supports only COMPLIANT, NON_CO"""

    compliance_contributor_count: Optional[ComplianceContributorCount] = Field(
        default=UNSET, alias="ComplianceContributorCount"
    )


class ComplianceDict(TypedDict):
    compliance_type: NotRequired[ComplianceTypeOrStr]
    compliance_contributor_count: NotRequired[ComplianceContributorCountDict]
