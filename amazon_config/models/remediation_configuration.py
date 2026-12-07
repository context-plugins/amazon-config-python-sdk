from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_controls import ExecutionControls, ExecutionControlsDict
from .remediation_parameter_value import RemediationParameterValue, RemediationParameterValueDict


class RemediationConfiguration(SdkBaseModel):
    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule."""

    target_type: Literal["SSM_DOCUMENT"] = Field(default="SSM_DOCUMENT", alias="TargetType")
    """The type of the target. Target executes remediation. For example, SSM document."""

    target_id: str = Field(alias="TargetId")
    """Target ID is the name of the SSM document."""

    target_version: Optional[str] = Field(default=UNSET, alias="TargetVersion")
    """Version of the target. For example, version of the SSM document. If you make backward incompatible changes to the
    SSM document, you must call PutRemediationConfiguration API again to ensure the remediations can run."""

    parameters: Optional[dict[str, RemediationParameterValue]] = Field(default=UNSET, alias="Parameters")
    """An object of the RemediationParameterValue."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of a resource."""

    automatic: Optional[bool] = Field(default=UNSET, alias="Automatic")
    """The remediation is triggered automatically."""

    execution_controls: Optional[ExecutionControls] = Field(default=UNSET, alias="ExecutionControls")
    maximum_automatic_attempts: Optional[int] = Field(default=UNSET, alias="MaximumAutomaticAttempts")
    """The maximum number of failed attempts for auto-remediation. If you do not select a number, the default is 5. For
    example, if you specify MaximumAutomaticAttempts as 5 with RetryAttemptSeconds as 50 seconds, Config will put a
    RemediationException on your behalf for the failing resource after the 5th failed attempt within 50 seconds."""

    retry_attempt_seconds: Optional[int] = Field(default=UNSET, alias="RetryAttemptSeconds")
    """Time window to determine whether or not to add a remediation exception to prevent infinite remediation attempts.
    If MaximumAutomaticAttempts remediation attempts have been made under RetryAttemptSeconds, a remediation exception
    will be added to the resource. If you do not select a number, the default is 60 seconds. For example, if you specify
    RetryAttemptSeconds as 50 seconds and MaximumAutomaticAttempts as 5, Config will run auto-remediations 5 times
    within 50 seconds before adding a remediation exception to the resource."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """Amazon Resource Name (ARN) of remediation configuration."""

    created_by_service: Optional[str] = Field(default=UNSET, alias="CreatedByService")
    """Name of the service that owns the service-linked rule, if applicable."""


class RemediationConfigurationDict(TypedDict):
    config_rule_name: str
    target_type: Literal["SSM_DOCUMENT"]
    target_id: str
    target_version: NotRequired[str]
    parameters: NotRequired[dict[str, RemediationParameterValueDict]]
    resource_type: NotRequired[str]
    automatic: NotRequired[bool]
    execution_controls: NotRequired[ExecutionControlsDict]
    maximum_automatic_attempts: NotRequired[int]
    retry_attempt_seconds: NotRequired[int]
    arn: NotRequired[str]
    created_by_service: NotRequired[str]
