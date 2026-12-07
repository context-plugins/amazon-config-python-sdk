from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConfigurationRecorderStatusRequest(SdkBaseModel):
    configuration_recorder_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigurationRecorderNames")
    """The name of the configuration recorder. If the name is not specified, the operation returns the status for the
    customer managed configuration recorder configured for the account, if applicable. When making a request to this
    operation, you can only specify one configuration recorder."""

    service_principal: Optional[str] = Field(default=UNSET, alias="ServicePrincipal")
    """For service-linked configuration recorders, you can use the service principal of the linked Amazon Web Services
    service to specify the configuration recorder. This field is only supported for Amazon Web Services service
    principals. For third-party service-linked configuration recorders, use Arn instead."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the configuration recorder that you want to specify."""


class DescribeConfigurationRecorderStatusRequestDict(TypedDict):
    configuration_recorder_names: NotRequired[list[str]]
    service_principal: NotRequired[str]
    arn: NotRequired[str]
