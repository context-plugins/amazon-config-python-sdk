from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scope_configuration import ScopeConfiguration, ScopeConfigurationDict
from .tag_model import TagModel, TagModelDict


class PutThirdPartyServiceLinkedConfigurationRecorderRequest(SdkBaseModel):
    service_principal: str = Field(alias="ServicePrincipal")
    """The service principal of the Amazon Web Services service for the service-linked configuration recorder that you
    want to create."""

    connector_arn: str = Field(alias="ConnectorArn")
    """The Amazon Resource Name (ARN) of the connector that specifies the connection between the third-party cloud
    service provider and Config. The specified connector must exist."""

    scope_configuration: ScopeConfiguration = Field(alias="ScopeConfiguration")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for a service-linked configuration recorder. Each tag consists of a key and an optional value, both of
    which you define."""


class PutThirdPartyServiceLinkedConfigurationRecorderRequestDict(TypedDict):
    service_principal: str
    connector_arn: str
    scope_configuration: ScopeConfigurationDict
    tags: NotRequired[list[TagModelDict]]
