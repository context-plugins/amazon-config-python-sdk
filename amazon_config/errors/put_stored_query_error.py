from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutStoredQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutStoredQueryError:
    def map(self, status_code: int, content: bytes) -> PutStoredQueryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_stored_query_error_mapper: Final[ErrorMapper[PutStoredQueryErrorBody]] = _PutStoredQueryError()
