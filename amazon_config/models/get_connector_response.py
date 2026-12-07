from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connector import Connector, ConnectorDict


class GetConnectorResponse(SdkBaseModel):
    connector: Connector = Field(alias="Connector")


class GetConnectorResponseDict(TypedDict):
    connector: ConnectorDict
