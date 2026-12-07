from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AzureConnectorConfiguration(SdkBaseModel):
    tenant_identifier: str = Field(alias="tenantIdentifier")
    """The Azure tenant identifier."""

    client_identifier: str = Field(alias="clientIdentifier")
    """The Azure client identifier."""


class AzureConnectorConfigurationDict(TypedDict):
    tenant_identifier: str
    client_identifier: str
