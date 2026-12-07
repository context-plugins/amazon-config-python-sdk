from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.provider import ProviderOrStr


class ConnectorSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the connector."""

    name: str
    """The name of the connector."""

    provider: ProviderOrStr
    """The third-party cloud service provider. Valid values: AZURE – The connector is for Microsoft Azure GCP – The
    connector is for Google Cloud"""

    tenant_identifier: Optional[str] = Field(default=UNSET, alias="tenantIdentifier")
    """The Azure tenant identifier for the connector. Returned only for Azure connectors."""

    gcp_organization_id: Optional[str] = Field(default=UNSET, alias="gcpOrganizationId")
    """The Google Cloud organization ID for the connector. Returned only for Google Cloud connectors."""

    service_account_email: Optional[str] = Field(default=UNSET, alias="serviceAccountEmail")
    """The email address of the Google Cloud service account for the connector. Returned only for Google Cloud
    connectors."""

    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The date and time that the connector was created."""


class ConnectorSummaryDict(TypedDict):
    arn: str
    name: str
    provider: ProviderOrStr
    tenant_identifier: NotRequired[str]
    gcp_organization_id: NotRequired[str]
    service_account_email: NotRequired[str]
    created_time: RFC3339DateTime
