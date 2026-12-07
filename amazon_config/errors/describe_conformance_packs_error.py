from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConformancePacksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConformancePacksError:
    def map(self, status_code: int, content: bytes) -> DescribeConformancePacksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_conformance_packs_error_mapper: Final[
    ErrorMapper[DescribeConformancePacksErrorBody]
] = _DescribeConformancePacksError()
