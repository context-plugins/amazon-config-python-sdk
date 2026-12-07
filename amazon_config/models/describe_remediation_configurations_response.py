from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_configuration import RemediationConfiguration, RemediationConfigurationDict


class DescribeRemediationConfigurationsResponse(SdkBaseModel):
    remediation_configurations: Optional[list[RemediationConfiguration]] = Field(
        default=UNSET, alias="RemediationConfigurations"
    )
    """Returns a remediation configuration object."""


class DescribeRemediationConfigurationsResponseDict(TypedDict):
    remediation_configurations: NotRequired[list[RemediationConfigurationDict]]
