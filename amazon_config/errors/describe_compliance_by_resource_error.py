from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeComplianceByResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeComplianceByResourceError:
    def map(self, status_code: int, content: bytes) -> DescribeComplianceByResourceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_compliance_by_resource_error_mapper: Final[
    ErrorMapper[DescribeComplianceByResourceErrorBody]
] = _DescribeComplianceByResourceError()
