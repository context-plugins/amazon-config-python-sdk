from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComplianceDetailsByResourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComplianceDetailsByResourceError:
    def map(self, status_code: int, content: bytes) -> GetComplianceDetailsByResourceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compliance_details_by_resource_error_mapper: Final[
    ErrorMapper[GetComplianceDetailsByResourceErrorBody]
] = _GetComplianceDetailsByResourceError()
