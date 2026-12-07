from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteOrganizationConformancePackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteOrganizationConformancePackError:
    def map(self, status_code: int, content: bytes) -> DeleteOrganizationConformancePackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_organization_conformance_pack_error_mapper: Final[
    ErrorMapper[DeleteOrganizationConformancePackErrorBody]
] = _DeleteOrganizationConformancePackError()
