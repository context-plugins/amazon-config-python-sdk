from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .connector_configuration import ConnectorConfiguration, ConnectorConfigurationDict


class Connector(SdkBaseModel):
    name: str
    """The name of the connector."""

    arn: str
    """The Amazon Resource Name (ARN) of the connector."""

    connector_configuration: ConnectorConfiguration = Field(alias="connectorConfiguration")
    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The date and time that the connector was created."""


class ConnectorDict(TypedDict):
    name: str
    arn: str
    connector_configuration: ConnectorConfigurationDict
    created_time: RFC3339DateTime
