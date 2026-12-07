from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provider_aws_config_operations_api import ProviderAwsConfigOperationsApiOrStr
from .enums.recording_scope_configuration_recorder_summary import RecordingScopeConfigurationRecorderSummaryOrStr


class ConfigurationRecorderSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the configuration recorder."""

    name: str
    """The name of the configuration recorder."""

    service_principal: Optional[str] = Field(default=UNSET, alias="servicePrincipal")
    """For service-linked configuration recorders, indicates which Amazon Web Services service the configuration
    recorder is linked to."""

    recording_scope: RecordingScopeConfigurationRecorderSummaryOrStr = Field(alias="recordingScope")
    """Indicates whether the ConfigurationItems in scope for the configuration recorder are recorded for free (INTERNAL)
    or if you are charged a service fee for recording (PAID)."""

    provider: Optional[ProviderAwsConfigOperationsApiOrStr] = UNSET
    """For service-linked configuration recorders that record resources from a third-party cloud service provider,
    indicates the cloud service provider. Valid values: AZURE – The recorder records resources from Microsoft Azure GCP
    – The recorder records resources from Google Cloud"""


class ConfigurationRecorderSummaryDict(TypedDict):
    arn: str
    name: str
    service_principal: NotRequired[str]
    recording_scope: RecordingScopeConfigurationRecorderSummaryOrStr
    provider: NotRequired[ProviderAwsConfigOperationsApiOrStr]
