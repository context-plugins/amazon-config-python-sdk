from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeOrganizationConformancePacksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeOrganizationConformancePacksError:
    def map(self, status_code: int, content: bytes) -> DescribeOrganizationConformancePacksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_organization_conformance_packs_error_mapper: Final[
    ErrorMapper[DescribeOrganizationConformancePacksErrorBody]
] = _DescribeOrganizationConformancePacksError()
