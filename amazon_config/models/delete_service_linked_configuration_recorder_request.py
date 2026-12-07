from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteServiceLinkedConfigurationRecorderRequest(SdkBaseModel):
    service_principal: Optional[str] = Field(default=UNSET, alias="ServicePrincipal")
    """The service principal of the Amazon Web Services service for the service-linked configuration recorder that you
    want to delete. This field is only supported for Amazon Web Services service principals. For third-party
    service-linked configuration recorders, use Arn instead."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the service-linked configuration recorder that you want to delete. For
    third-party service-linked configuration recorders, you must use Arn. You must specify exactly one of Arn or
    ServicePrincipal."""


class DeleteServiceLinkedConfigurationRecorderRequestDict(TypedDict):
    service_principal: NotRequired[str]
    arn: NotRequired[str]
