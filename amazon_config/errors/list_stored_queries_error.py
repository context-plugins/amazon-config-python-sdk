from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStoredQueriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStoredQueriesError:
    def map(self, status_code: int, content: bytes) -> ListStoredQueriesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_stored_queries_error_mapper: Final[ErrorMapper[ListStoredQueriesErrorBody]] = _ListStoredQueriesError()
