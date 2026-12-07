from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAggregateComplianceByConformancePacksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAggregateComplianceByConformancePacksError:
    def map(self, status_code: int, content: bytes) -> DescribeAggregateComplianceByConformancePacksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_aggregate_compliance_by_conformance_packs_error_mapper: Final[
    ErrorMapper[DescribeAggregateComplianceByConformancePacksErrorBody]
] = _DescribeAggregateComplianceByConformancePacksError()
