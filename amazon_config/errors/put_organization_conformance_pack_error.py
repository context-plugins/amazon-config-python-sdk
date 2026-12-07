from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutOrganizationConformancePackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutOrganizationConformancePackError:
    def map(self, status_code: int, content: bytes) -> PutOrganizationConformancePackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_organization_conformance_pack_error_mapper: Final[
    ErrorMapper[PutOrganizationConformancePackErrorBody]
] = _PutOrganizationConformancePackError()
