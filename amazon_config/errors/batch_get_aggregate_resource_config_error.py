from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetAggregateResourceConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetAggregateResourceConfigError:
    def map(self, status_code: int, content: bytes) -> BatchGetAggregateResourceConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_aggregate_resource_config_error_mapper: Final[
    ErrorMapper[BatchGetAggregateResourceConfigErrorBody]
] = _BatchGetAggregateResourceConfigError()
