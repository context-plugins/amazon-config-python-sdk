from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetConformancePackComplianceDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetConformancePackComplianceDetailsError:
    def map(self, status_code: int, content: bytes) -> GetConformancePackComplianceDetailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_conformance_pack_compliance_details_error_mapper: Final[
    ErrorMapper[GetConformancePackComplianceDetailsErrorBody]
] = _GetConformancePackComplianceDetailsError()
