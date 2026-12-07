from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAggregationAuthorizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAggregationAuthorizationError:
    def map(self, status_code: int, content: bytes) -> PutAggregationAuthorizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_aggregation_authorization_error_mapper: Final[
    ErrorMapper[PutAggregationAuthorizationErrorBody]
] = _PutAggregationAuthorizationError()
