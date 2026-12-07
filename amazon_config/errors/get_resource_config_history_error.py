from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetResourceConfigHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetResourceConfigHistoryError:
    def map(self, status_code: int, content: bytes) -> GetResourceConfigHistoryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_resource_config_history_error_mapper: Final[
    ErrorMapper[GetResourceConfigHistoryErrorBody]
] = _GetResourceConfigHistoryError()
