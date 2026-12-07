from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scope(SdkBaseModel):
    compliance_resource_types: Optional[list[str]] = Field(default=UNSET, alias="ComplianceResourceTypes")
    """The resource types of only those Amazon Web Services resources that you want to trigger an evaluation for the
    rule. You can only specify one type if you also specify a resource ID for ComplianceResourceId."""

    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """The tag key that is applied to only those Amazon Web Services resources that you want to trigger an evaluation
    for the rule."""

    tag_value: Optional[str] = Field(default=UNSET, alias="TagValue")
    """The tag value applied to only those Amazon Web Services resources that you want to trigger an evaluation for the
    rule. If you specify a value for TagValue, you must also specify a value for TagKey."""

    compliance_resource_id: Optional[str] = Field(default=UNSET, alias="ComplianceResourceId")
    """The ID of the only Amazon Web Services resource that you want to trigger an evaluation for the rule. If you
    specify a resource ID, you must specify one resource type for ComplianceResourceTypes."""

    service_principals: Optional[list[str]] = Field(default=UNSET, alias="ServicePrincipals")
    """The service principals of the Amazon Web Services services for the rule. The field is populated only if the
    service-linked rule is created by a service. The field is empty if you create your own rule."""


class ScopeDict(TypedDict):
    compliance_resource_types: NotRequired[list[str]]
    tag_key: NotRequired[str]
    tag_value: NotRequired[str]
    compliance_resource_id: NotRequired[str]
    service_principals: NotRequired[list[str]]
