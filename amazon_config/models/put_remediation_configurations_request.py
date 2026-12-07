from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .remediation_configuration import RemediationConfiguration, RemediationConfigurationDict


class PutRemediationConfigurationsRequest(SdkBaseModel):
    remediation_configurations: list[RemediationConfiguration] = Field(alias="RemediationConfigurations")
    """A list of remediation configuration objects."""


class PutRemediationConfigurationsRequestDict(TypedDict):
    remediation_configurations: list[RemediationConfigurationDict]
