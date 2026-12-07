from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOrganizationConformancePackDetailedStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOrganizationConformancePackDetailedStatusError:
    def map(self, status_code: int, content: bytes) -> GetOrganizationConformancePackDetailedStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_organization_conformance_pack_detailed_status_error_mapper: Final[
    ErrorMapper[GetOrganizationConformancePackDetailedStatusErrorBody]
] = _GetOrganizationConformancePackDetailedStatusError()
