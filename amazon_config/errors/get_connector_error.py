from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetConnectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetConnectorError:
    def map(self, status_code: int, content: bytes) -> GetConnectorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_connector_error_mapper: Final[ErrorMapper[GetConnectorErrorBody]] = _GetConnectorError()
