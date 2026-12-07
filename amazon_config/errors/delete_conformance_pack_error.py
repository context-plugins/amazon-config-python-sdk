from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConformancePackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConformancePackError:
    def map(self, status_code: int, content: bytes) -> DeleteConformancePackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_conformance_pack_error_mapper: Final[ErrorMapper[DeleteConformancePackErrorBody]] = _DeleteConformancePackError()
