from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConformancePackComplianceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConformancePackComplianceError:
    def map(self, status_code: int, content: bytes) -> DescribeConformancePackComplianceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_conformance_pack_compliance_error_mapper: Final[
    ErrorMapper[DescribeConformancePackComplianceErrorBody]
] = _DescribeConformancePackComplianceError()
