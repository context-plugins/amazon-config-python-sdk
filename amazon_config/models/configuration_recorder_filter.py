from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_name_aws_config_operations_api import FilterNameAwsConfigOperationsApiOrStr


class ConfigurationRecorderFilter(SdkBaseModel):
    filter_name: Optional[FilterNameAwsConfigOperationsApiOrStr] = Field(default=UNSET, alias="filterName")
    """The name of the type of filter. Currently, only recordingScope is supported."""

    filter_value: Optional[list[str]] = Field(default=UNSET, alias="filterValue")
    """The value of the filter. For recordingScope, valid values include: INTERNAL and PAID. INTERNAL indicates that the
    ConfigurationItems in scope for the configuration recorder are recorded for free. PAID indicates that the
    ConfigurationItems in scope for the configuration recorder impact the costs to your bill."""


class ConfigurationRecorderFilterDict(TypedDict):
    filter_name: NotRequired[FilterNameAwsConfigOperationsApiOrStr]
    filter_value: NotRequired[list[str]]
