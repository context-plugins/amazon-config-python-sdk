from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_connector_configuration import AzureConnectorConfiguration, AzureConnectorConfigurationDict
from .gcp_connector_configuration import GcpConnectorConfiguration, GcpConnectorConfigurationDict


class ConnectorConfiguration(SdkBaseModel):
    azure: Optional[AzureConnectorConfiguration] = UNSET
    gcp: Optional[GcpConnectorConfiguration] = UNSET


class ConnectorConfigurationDict(TypedDict):
    azure: NotRequired[AzureConnectorConfigurationDict]
    gcp: NotRequired[GcpConnectorConfigurationDict]
