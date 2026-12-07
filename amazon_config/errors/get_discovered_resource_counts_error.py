from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDiscoveredResourceCountsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDiscoveredResourceCountsError:
    def map(self, status_code: int, content: bytes) -> GetDiscoveredResourceCountsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_discovered_resource_counts_error_mapper: Final[
    ErrorMapper[GetDiscoveredResourceCountsErrorBody]
] = _GetDiscoveredResourceCountsError()
