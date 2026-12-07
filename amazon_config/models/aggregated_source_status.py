from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_update_status import LastUpdateStatusOrStr
from .enums.source_type import SourceTypeOrStr


class AggregatedSourceStatus(SdkBaseModel):
    source_id: Optional[str] = Field(default=UNSET, alias="SourceId")
    """The source account ID or an organization."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The source account or an organization."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The region authorized to collect aggregated data."""

    last_update_status: Optional[LastUpdateStatusOrStr] = Field(default=UNSET, alias="LastUpdateStatus")
    """Filters the last updated status type. Valid value FAILED indicates errors while moving data. Valid value
    SUCCEEDED indicates the data was successfully moved. Valid value OUTDATED indicates the data is not the most
    recent."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The time of the last update."""

    last_error_code: Optional[str] = Field(default=UNSET, alias="LastErrorCode")
    """The error code that Config returned when the source account aggregation last failed."""

    last_error_message: Optional[str] = Field(default=UNSET, alias="LastErrorMessage")
    """The message indicating that the source account aggregation failed due to an error."""


class AggregatedSourceStatusDict(TypedDict):
    source_id: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    aws_region: NotRequired[str]
    last_update_status: NotRequired[LastUpdateStatusOrStr]
    last_update_time: NotRequired[RFC3339DateTime]
    last_error_code: NotRequired[str]
    last_error_message: NotRequired[str]
