from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SelectAggregateResourceConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SelectAggregateResourceConfigError:
    def map(self, status_code: int, content: bytes) -> SelectAggregateResourceConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


select_aggregate_resource_config_error_mapper: Final[
    ErrorMapper[SelectAggregateResourceConfigErrorBody]
] = _SelectAggregateResourceConfigError()
