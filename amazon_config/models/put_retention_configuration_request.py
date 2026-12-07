from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutRetentionConfigurationRequest(SdkBaseModel):
    retention_period_in_days: int = Field(alias="RetentionPeriodInDays")
    """Number of days Config stores your historical information. Currently, only applicable to the configuration item
    history."""


class PutRetentionConfigurationRequestDict(TypedDict):
    retention_period_in_days: int
