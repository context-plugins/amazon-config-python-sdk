from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComplianceSummaryByResourceTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComplianceSummaryByResourceTypeError:
    def map(self, status_code: int, content: bytes) -> GetComplianceSummaryByResourceTypeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compliance_summary_by_resource_type_error_mapper: Final[
    ErrorMapper[GetComplianceSummaryByResourceTypeErrorBody]
] = _GetComplianceSummaryByResourceTypeError()
