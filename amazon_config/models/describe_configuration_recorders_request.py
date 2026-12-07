from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConfigurationRecordersRequest(SdkBaseModel):
    configuration_recorder_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigurationRecorderNames")
    """A list of names of the configuration recorders that you want to specify. When making a request to this operation,
    you can only specify one configuration recorder."""

    service_principal: Optional[str] = Field(default=UNSET, alias="ServicePrincipal")
    """For service-linked configuration recorders, you can use the service principal of the linked Amazon Web Services
    service to specify the configuration recorder. This field is only supported for Amazon Web Services service
    principals. For third-party service-linked configuration recorders, use Arn instead."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the configuration recorder that you want to specify."""


class DescribeConfigurationRecordersRequestDict(TypedDict):
    configuration_recorder_names: NotRequired[list[str]]
    service_principal: NotRequired[str]
    arn: NotRequired[str]
