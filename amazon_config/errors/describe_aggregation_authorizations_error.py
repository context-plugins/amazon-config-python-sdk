from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAggregationAuthorizationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAggregationAuthorizationsError:
    def map(self, status_code: int, content: bytes) -> DescribeAggregationAuthorizationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_aggregation_authorizations_error_mapper: Final[
    ErrorMapper[DescribeAggregationAuthorizationsErrorBody]
] = _DescribeAggregationAuthorizationsError()
