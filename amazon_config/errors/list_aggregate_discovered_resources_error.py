from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAggregateDiscoveredResourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAggregateDiscoveredResourcesError:
    def map(self, status_code: int, content: bytes) -> ListAggregateDiscoveredResourcesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_aggregate_discovered_resources_error_mapper: Final[
    ErrorMapper[ListAggregateDiscoveredResourcesErrorBody]
] = _ListAggregateDiscoveredResourcesError()
