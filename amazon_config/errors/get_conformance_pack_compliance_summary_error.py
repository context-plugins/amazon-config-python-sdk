from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetConformancePackComplianceSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetConformancePackComplianceSummaryError:
    def map(self, status_code: int, content: bytes) -> GetConformancePackComplianceSummaryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_conformance_pack_compliance_summary_error_mapper: Final[
    ErrorMapper[GetConformancePackComplianceSummaryErrorBody]
] = _GetConformancePackComplianceSummaryError()
