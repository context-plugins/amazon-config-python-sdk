from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAggregationAuthorizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAggregationAuthorizationError:
    def map(self, status_code: int, content: bytes) -> DeleteAggregationAuthorizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_aggregation_authorization_error_mapper: Final[
    ErrorMapper[DeleteAggregationAuthorizationErrorBody]
] = _DeleteAggregationAuthorizationError()
