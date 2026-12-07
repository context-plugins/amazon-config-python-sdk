from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetResourceEvaluationSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetResourceEvaluationSummaryError:
    def map(self, status_code: int, content: bytes) -> GetResourceEvaluationSummaryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_resource_evaluation_summary_error_mapper: Final[
    ErrorMapper[GetResourceEvaluationSummaryErrorBody]
] = _GetResourceEvaluationSummaryError()
