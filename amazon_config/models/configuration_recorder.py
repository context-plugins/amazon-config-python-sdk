from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recording_scope import RecordingScopeOrStr
from .recording_group import RecordingGroup, RecordingGroupDict
from .recording_mode import RecordingMode, RecordingModeDict
from .scope_configuration import ScopeConfiguration, ScopeConfigurationDict


class ConfigurationRecorder(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the specified configuration recorder."""

    name: Optional[str] = UNSET
    """The name of the configuration recorder. For customer managed configuration recorders, Config automatically
    assigns the name of "default" when creating a configuration recorder if you do not specify a name at creation time.
    For service-linked configuration recorders, Config automatically assigns a name that has the prefix
    "AWSConfigurationRecorderFor" to a new service-linked configuration recorder. Changing the name of a configuration
    recorder To change the name of the customer managed configuration recorder, you must delete it and create a new
    customer managed configuration recorder with a new"""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleARN")
    """The Amazon Resource Name (ARN) of the IAM role assumed by Config and used by the specified configuration
    recorder. The server will reject a request without a defined roleARN for the configuration recorder While the API
    model does not require this field, the server will reject a request without a defined roleARN for the configuration
    recorder. Policies and compliance results IAM policies and other policies managed in Organizations can impact
    whether Config has permissions to record configuration changes for your resources. Additionally, rules directly
    evaluate the configuration of a resource an"""

    recording_group: Optional[RecordingGroup] = Field(default=UNSET, alias="recordingGroup")
    recording_mode: Optional[RecordingMode] = Field(default=UNSET, alias="recordingMode")
    recording_scope: Optional[RecordingScopeOrStr] = Field(default=UNSET, alias="recordingScope")
    """Specifies whether the ConfigurationItems in scope for the specified configuration recorder are recorded for free
    (INTERNAL) or if it impacts the costs to your bill (PAID)."""

    service_principal: Optional[str] = Field(default=UNSET, alias="servicePrincipal")
    """For service-linked configuration recorders, specifies the linked Amazon Web Services service for the
    configuration recorder."""

    connector_arn: Optional[str] = Field(default=UNSET, alias="connectorArn")
    """The Amazon Resource Name (ARN) of the connector that specifies the connection between a third-party cloud service
    provider and Config."""

    scope_configuration: Optional[ScopeConfiguration] = Field(default=UNSET, alias="scopeConfiguration")


class ConfigurationRecorderDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    role_arn: NotRequired[str]
    recording_group: NotRequired[RecordingGroupDict]
    recording_mode: NotRequired[RecordingModeDict]
    recording_scope: NotRequired[RecordingScopeOrStr]
    service_principal: NotRequired[str]
    connector_arn: NotRequired[str]
    scope_configuration: NotRequired[ScopeConfigurationDict]
