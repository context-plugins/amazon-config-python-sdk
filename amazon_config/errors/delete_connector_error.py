from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConnectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConnectorError:
    def map(self, status_code: int, content: bytes) -> DeleteConnectorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_connector_error_mapper: Final[ErrorMapper[DeleteConnectorErrorBody]] = _DeleteConnectorError()
