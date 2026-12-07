from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePendingAggregationRequestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePendingAggregationRequestsError:
    def map(self, status_code: int, content: bytes) -> DescribePendingAggregationRequestsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_pending_aggregation_requests_error_mapper: Final[
    ErrorMapper[DescribePendingAggregationRequestsErrorBody]
] = _DescribePendingAggregationRequestsError()
