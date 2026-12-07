from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListConformancePackComplianceScoresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListConformancePackComplianceScoresError:
    def map(self, status_code: int, content: bytes) -> ListConformancePackComplianceScoresErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_conformance_pack_compliance_scores_error_mapper: Final[
    ErrorMapper[ListConformancePackComplianceScoresErrorBody]
] = _ListConformancePackComplianceScoresError()
