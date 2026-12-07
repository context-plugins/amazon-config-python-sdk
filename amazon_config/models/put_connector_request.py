from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict
from .tag_model import TagModel, TagModelDict


class PutConnectorRequest(SdkBaseModel):
    connector_configuration: ConnectorConfiguration = Field(alias="ConnectorConfiguration")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the connector. Each tag consists of a key and an optional value, both of which you define."""


class PutConnectorRequestDict(TypedDict):
    connector_configuration: ConnectorConfigurationDict
    tags: NotRequired[list[TagModelDict]]
