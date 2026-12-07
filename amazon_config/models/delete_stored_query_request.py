from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStoredQueryRequest(SdkBaseModel):
    query_name: str = Field(alias="QueryName")
    """The name of the query that you want to delete."""


class DeleteStoredQueryRequestDict(TypedDict):
    query_name: str
