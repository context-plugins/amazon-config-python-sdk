from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutConnectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutConnectorError:
    def map(self, status_code: int, content: bytes) -> PutConnectorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_connector_error_mapper: Final[ErrorMapper[PutConnectorErrorBody]] = _PutConnectorError()
