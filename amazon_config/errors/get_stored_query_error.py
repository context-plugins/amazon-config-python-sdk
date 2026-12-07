from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetStoredQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetStoredQueryError:
    def map(self, status_code: int, content: bytes) -> GetStoredQueryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_stored_query_error_mapper: Final[ErrorMapper[GetStoredQueryErrorBody]] = _GetStoredQueryError()
