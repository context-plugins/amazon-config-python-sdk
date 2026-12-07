from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateSsmDocumentDetails(SdkBaseModel):
    document_name: str = Field(alias="DocumentName")
    """The name or Amazon Resource Name (ARN) of the SSM document to use to create a conformance pack. If you use the
    document name, Config checks only your account and Amazon Web Services Region for the SSM document."""

    document_version: Optional[str] = Field(default=UNSET, alias="DocumentVersion")
    """The version of the SSM document to use to create a conformance pack. By default, Config uses the latest version.
    This field is optional."""


class TemplateSsmDocumentDetailsDict(TypedDict):
    document_name: str
    document_version: NotRequired[str]
