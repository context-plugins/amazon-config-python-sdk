from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutOrganizationConfigRuleResponse(SdkBaseModel):
    organization_config_rule_arn: Optional[str] = Field(default=UNSET, alias="OrganizationConfigRuleArn")
    """The Amazon Resource Name (ARN) of an organization Config rule."""


class PutOrganizationConfigRuleResponseDict(TypedDict):
    organization_config_rule_arn: NotRequired[str]
