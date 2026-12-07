from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePendingAggregationRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePendingAggregationRequestError:
    def map(self, status_code: int, content: bytes) -> DeletePendingAggregationRequestErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_pending_aggregation_request_error_mapper: Final[
    ErrorMapper[DeletePendingAggregationRequestErrorBody]
] = _DeletePendingAggregationRequestError()
