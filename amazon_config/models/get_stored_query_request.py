from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStoredQueryRequest(SdkBaseModel):
    query_name: str = Field(alias="QueryName")
    """The name of the query."""


class GetStoredQueryRequestDict(TypedDict):
    query_name: str
