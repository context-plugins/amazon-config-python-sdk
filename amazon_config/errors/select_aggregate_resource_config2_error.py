from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SelectAggregateResourceConfig2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SelectAggregateResourceConfig2Error:
    def map(self, status_code: int, content: bytes) -> SelectAggregateResourceConfig2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


select_aggregate_resource_config2_error_mapper: Final[
    ErrorMapper[SelectAggregateResourceConfig2ErrorBody]
] = _SelectAggregateResourceConfig2Error()
