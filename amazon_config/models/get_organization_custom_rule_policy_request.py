from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetOrganizationCustomRulePolicyRequest(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name of your organization Config Custom Policy rule."""


class GetOrganizationCustomRulePolicyRequestDict(TypedDict):
    organization_config_rule_name: str
