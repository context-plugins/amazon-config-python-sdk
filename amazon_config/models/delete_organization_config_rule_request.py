from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteOrganizationConfigRuleRequest(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name of organization Config rule that you want to delete."""


class DeleteOrganizationConfigRuleRequestDict(TypedDict):
    organization_config_rule_name: str
