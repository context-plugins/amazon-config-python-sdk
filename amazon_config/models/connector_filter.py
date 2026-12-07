from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_name import FilterNameOrStr


class ConnectorFilter(SdkBaseModel):
    filter_name: Optional[FilterNameOrStr] = Field(default=UNSET, alias="filterName")
    """The name of the filter. Currently, only provider is supported."""

    filter_values: Optional[list[str]] = Field(default=UNSET, alias="filterValues")
    """The value of the filter. For provider, valid values include: AZURE – The connector is for Microsoft Azure GCP –
    The connector is for Google Cloud"""


class ConnectorFilterDict(TypedDict):
    filter_name: NotRequired[FilterNameOrStr]
    filter_values: NotRequired[list[str]]
