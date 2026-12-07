from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConformancePackStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConformancePackStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeConformancePackStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_conformance_pack_status_error_mapper: Final[
    ErrorMapper[DescribeConformancePackStatusErrorBody]
] = _DescribeConformancePackStatusError()
