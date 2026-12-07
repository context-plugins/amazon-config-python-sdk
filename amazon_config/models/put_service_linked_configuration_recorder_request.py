from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutServiceLinkedConfigurationRecorderRequest(SdkBaseModel):
    service_principal: str = Field(alias="ServicePrincipal")
    """The service principal of the Amazon Web Services service for the service-linked configuration recorder that you
    want to create."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for a service-linked configuration recorder. Each tag consists of a key and an optional value, both of
    which you define."""


class PutServiceLinkedConfigurationRecorderRequestDict(TypedDict):
    service_principal: str
    tags: NotRequired[list[TagModelDict]]
