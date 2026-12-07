from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupByKeyGetAggregateConformancePackComplianceSummaryRequest(str, Enum):
    """Groups the result based on Amazon Web Services account ID or Amazon Web Services Region."""

    ACCOUNT_ID = "ACCOUNT_ID"
    AWS_REGION = "AWS_REGION"

    __str__ = str.__str__


GroupByKeyGetAggregateConformancePackComplianceSummaryRequestOrStr: TypeAlias = Annotated[
    GroupByKeyGetAggregateConformancePackComplianceSummaryRequest | str,
    open_enum_validator(GroupByKeyGetAggregateConformancePackComplianceSummaryRequest),
]
