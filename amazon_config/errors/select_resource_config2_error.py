from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SelectResourceConfig2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SelectResourceConfig2Error:
    def map(self, status_code: int, content: bytes) -> SelectResourceConfig2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


select_resource_config2_error_mapper: Final[ErrorMapper[SelectResourceConfig2ErrorBody]] = _SelectResourceConfig2Error()
