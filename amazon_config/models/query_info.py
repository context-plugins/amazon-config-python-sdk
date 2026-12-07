from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_info import FieldInfo, FieldInfoDict


class QueryInfo(SdkBaseModel):
    select_fields: Optional[list[FieldInfo]] = Field(default=UNSET, alias="SelectFields")
    """Returns a FieldInfo object."""


class QueryInfoDict(TypedDict):
    select_fields: NotRequired[list[FieldInfoDict]]
